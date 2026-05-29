import platform

print("Polizky AI Cloud Lab - GPU smoke test")
print("Python platform:", platform.platform())

try:
    import torch
    print("torch:", torch.__version__)
    print("cuda available:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("gpu count:", torch.cuda.device_count())
        print("gpu name:", torch.cuda.get_device_name(0))
except Exception as exc:
    print("torch not available or GPU runtime not configured:", exc)
