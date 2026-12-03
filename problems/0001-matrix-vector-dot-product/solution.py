import torch

def matrix_dot_vector(a, b) -> torch.Tensor:
    
    a_t = torch.as_tensor(a)
    b_t = torch.as_tensor(b)

    if a_t.ndim != 2 or b_t.ndim != 1 or a_t.shape[1] != b_t.shape[0]:
        return torch.tensor(-1)

    # Align dtypes so mixed inputs (e.g., int list and float tensor) don't raise RuntimeError
    common_dtype = torch.promote_types(a_t.dtype, b_t.dtype)
    a_t = a_t.to(common_dtype)
    b_t = b_t.to(common_dtype)

    return torch.mv(a_t, b_t)