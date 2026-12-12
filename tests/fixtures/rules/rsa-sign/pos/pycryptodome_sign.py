from Crypto.Signature import pkcs1_15, pss

sig = pkcs1_15.new(key).sign(h)
sig2 = pss.new(key).sign(h)
