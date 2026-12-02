import sys, torch, numpy as np
print(sys.executable)          # 应该指向 ...\nn-journey\.venv\...
print(torch.__version__)
x = torch.tensor([1., 2.], requires_grad=True)
(x**2).sum().backward()
print(x.grad)                  # tensor([2., 4.])