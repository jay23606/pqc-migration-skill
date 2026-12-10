from cryptography.hazmat.primitives import padding as sym_padding
padder = sym_padding.PKCS7(128).padder()
# near-miss names must not match \bpadding\.OAEP\b
mypadding.OAEP(mgf=None, algorithm=None, label=None)
sym_padding.OAEPish = 1
