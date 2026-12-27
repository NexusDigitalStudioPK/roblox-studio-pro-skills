# Optional Blender toolchain

The Blender workflow is **OPTIONAL, not a requirement**. Prefer built-in Studio tools or an already available local Blender installation. Do not require a paid model-generation service, hosted GPU, subscription or asset marketplace.

Before attempting a local AI-assisted mesh workflow:
- Check the installed Blender/Python version and available disk/RAM/GPU.
- Treat 8 GB RAM as a practical low-resource warning threshold for heavy geometry/AI tools, not a guarantee that a workload will run.
- Check the specific model/runtime license, download size and hardware requirements before setup.
- Use local files only when the user requires offline/private processing.
- Never overwrite an existing blend, FBX or texture unless the user explicitly approves.
- Keep generation separate from cleanup, export and Studio import validation.
- If the local toolchain is unavailable, continue with manual Blender modeling or Studio primitives; do not pretend generation ran.

Existing repository scripts under this skill folder are optional utilities. Read the full script and its defaults before execution. The active installer does not copy these tools unless a manifest explicitly links them.
