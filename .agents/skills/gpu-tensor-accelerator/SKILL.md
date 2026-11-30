---
name: gpu-tensor-accelerator
description: "Supported GPU Capability Inspection & Diagnostics — read-only inspection of NVIDIA/AMD/Intel GPU compute capabilities, driver versions, VRAM, and thermal/power states using vendor-supported CLI tools and runtime APIs."
---

# Supported GPU Capability Inspection (`gpu-tensor-accelerator`)

This skill provides safe, read-only diagnostics for inspecting supported GPU hardware capabilities, driver versions, compute capability, VRAM availability, and thermal/power limits on user-owned workstations.

> [!IMPORTANT]
> This skill is strictly limited to **supported vendor capability inspection**. Do not use kernel exploits, unsigned firmware bypasses, VBIOS flashing, or unverified third-party executables.

---

## 1. Supported Capability Inspection Commands

### NVIDIA (`nvidia-smi`)
Use the official NVIDIA System Management Interface (`nvidia-smi`) to inspect device capabilities, driver version, compute capability, power limits, and thermals:

```bash
# Summary of GPU devices, driver version, CUDA version, and memory usage
nvidia-smi

# Query compute capability, device name, VRAM, and power state
nvidia-smi --query-gpu=name,driver_version,compute_cap,memory.total,memory.free,power.limit,temperature.gpu --format=csv,noheader

# Detailed performance, power, and temperature telemetry
nvidia-smi -q -d PERFORMANCE,POWER,TEMPERATURE
```

### Cross-Vendor & OS Diagnostics
* **Windows (DirectX / WMI):**
  ```powershell
  Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion, AdapterRAM, VideoProcessor
  ```
* **Linux (PCI & Kernel Driver Binding):**
  ```bash
  lspci -nnk | grep -A 3 -E "VGA|3D|Display"
  ```

---

## 2. Runtime Framework Inspection (PyTorch / TensorFlow)

Verify framework-level GPU visibility and supported precision modes (FP16/BF16/TF32) through standard runtime APIs:

```python
import torch

if torch.cuda.is_available():
    idx = torch.cuda.current_device()
    props = torch.cuda.get_device_properties(idx)
    print(f"Device: {props.name}")
    print(f"Compute Capability: {props.major}.{props.minor}")
    print(f"Total VRAM: {props.total_memory / (1024**3):.2f} GiB")
    print(f"BF16 Supported: {torch.cuda.is_bf16_supported()}")
else:
    print("CUDA GPU not available; falling back to CPU.")
```

---

## 3. Safety Boundaries

* Use only vendor-distributed drivers and official diagnostic CLIs (`nvidia-smi`, `rocm-smi`, OS WMI/DirectX, `lspci`).
* Never recommend VBIOS modification, firmware exploits, or unverified kernel modules.
* Confirm thermal headroom (`temperature.gpu`) and PSU/TDP limits via read-only telemetry before running sustained workloads.
