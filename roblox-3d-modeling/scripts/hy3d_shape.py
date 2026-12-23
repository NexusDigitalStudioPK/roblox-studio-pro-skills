"""Generate a base mesh from one reference image using a local Hunyuan3D-2 install.

Run with the Python environment shipped with the user's Hunyuan3D installation.
This script is local-only by default. Pass --allow-model-download only after the
user explicitly approves downloading missing model files.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--steps", type=int, default=30)
    parser.add_argument("--octree", type=int, default=380)
    parser.add_argument("--guidance", type=float, default=5.0)
    parser.add_argument("--seed", type=int, default=1234)
    parser.add_argument("--faces", type=int, default=40000)
    parser.add_argument("--subfolder", default="hunyuan3d-dit-v2-mini-turbo")
    parser.add_argument("--model", default="tencent/Hunyuan3D-2mini")
    parser.add_argument("--min-vram-gb", type=float, default=8.0)
    parser.add_argument("--allow-model-download", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.image.is_file():
        raise FileNotFoundError(f"Input image does not exist: {args.image}")
    if args.steps <= 0 or args.octree <= 0 or args.faces <= 0:
        raise ValueError("--steps, --octree, and --faces must be positive")
    if args.min_vram_gb <= 0:
        raise ValueError("--min-vram-gb must be positive")
    if args.out.exists() and not args.overwrite:
        raise FileExistsError(
            f"Output already exists: {args.out}. Pass --overwrite only after confirming."
        )

    root = Path(os.environ.get("HY3D_ROOT", r"E:\AI\Hunyuan3D2_WinPortable")).expanduser()
    package_root = root / "Hunyuan3D-2"
    if not root.is_dir() or not package_root.is_dir():
        raise FileNotFoundError(
            f"Hunyuan3D installation not found under {root}. Install/configure it separately; "
            "this helper will not download or install the runtime."
        )

    os.environ.setdefault("HF_HUB_CACHE", str(root / "HuggingFaceHub"))
    os.environ.setdefault("HY3DGEN_MODELS", str(root / "HuggingFaceHub"))
    sys.path.insert(0, str(package_root))

    import torch
    from PIL import Image

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA/NVIDIA GPU is unavailable; Hunyuan3D generation is blocked.")
    props = torch.cuda.get_device_properties(0)
    vram_gb = props.total_memory / (1024**3)
    if vram_gb < args.min_vram_gb:
        raise RuntimeError(
            f"GPU has {vram_gb:.1f} GB VRAM; configured minimum is {args.min_vram_gb:.1f} GB."
        )

    from hy3dgen.rembg import BackgroundRemover
    from hy3dgen.shapegen import (
        DegenerateFaceRemover,
        FaceReducer,
        FloaterRemover,
        Hunyuan3DDiTFlowMatchingPipeline,
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    start = time.time()
    print(f"[1/4] removing background from {args.image}", flush=True)
    image = Image.open(args.image).convert("RGB")
    image = BackgroundRemover()(image)
    no_bg_path = args.out.with_name(args.out.stem + "_nobg.png")
    if no_bg_path.exists() and not args.overwrite:
        raise FileExistsError(
            f"Background-removed image already exists: {no_bg_path}. "
            "Pass --overwrite only after confirming."
        )
    image.save(no_bg_path)

    print(f"[2/4] loading Hunyuan3D model (local_only={not args.allow_model_download})", flush=True)
    pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        args.model,
        subfolder=args.subfolder,
        use_safetensors=True,
        device="cuda",
        local_files_only=not args.allow_model_download,
    )
    try:
        pipeline.enable_flashvdm(mc_algo="mc")
    except Exception as exc:  # optional acceleration varies by install
        print(f"flashvdm unavailable; continuing without it: {exc}", flush=True)

    print(f"[3/4] generating mesh on {props.name} ({vram_gb:.1f} GB VRAM)", flush=True)
    mesh = pipeline(
        image=image,
        num_inference_steps=args.steps,
        guidance_scale=args.guidance,
        octree_resolution=args.octree,
        num_chunks=20000,
        generator=torch.manual_seed(args.seed),
        output_type="trimesh",
    )[0]

    print("[4/4] cleaning generated mesh", flush=True)
    mesh = FloaterRemover()(mesh)
    mesh = DegenerateFaceRemover()(mesh)
    mesh = FaceReducer()(mesh, max_facenum=args.faces)
    mesh.export(str(args.out))
    print(
        f"done: {args.out} faces={len(mesh.faces)} elapsed={time.time() - start:.0f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
