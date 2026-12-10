from cryptography.hazmat.primitives import padding as sym_padding
padder = sym_padding.PKCS7(128).padder()
# near-miss names must not match \bpadding\.PSS\b
mypadding.PSS(mgf=None, salt_length=0)
sym_padding.PSSish = 1
