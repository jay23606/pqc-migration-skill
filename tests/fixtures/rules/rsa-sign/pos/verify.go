err := rsa.VerifyPKCS1v15(pub, crypto.SHA256, hashed, sig)
err2 := rsa.VerifyPSS(pub, crypto.SHA256, hashed, sig, nil)
