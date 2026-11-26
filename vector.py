import sympy as sp

x, y, z = sp.symbols('x y z')

phi = x**3 + y**3 + z**3
grad_x = sp.diff(phi , x)
grad_y = sp.diff(phi , y)
grad_z = sp.diff(phi , z)
print("Gradient of x :", grad_x)
print("Gradient of y :", grad_y)
print("Gradient of z :", grad_z)

F1 = x**2
F2 = y**2
F3 = z**2
divergence = sp.diff(F1, x) + sp.diff(F2, y) + sp.diff(F3, z)
print("Divergence", divergence)

F1 = -y
F2 = x
F3 = 0
curl_x = sp.diff(F3, y) - sp.diff(F2, z)
curl_y = sp.diff(F1, z) - sp.diff(F3, x)
curl_z = sp.diff(F2, x) - sp.diff(F1, y)
print(f"curl of F = ({curl_x} , {curl_y} ,{curl_z})")
