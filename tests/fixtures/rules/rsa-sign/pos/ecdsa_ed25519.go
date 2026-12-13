package main

import (
	"crypto/ecdsa"
	"crypto/ed25519"
	"crypto/rand"
)

func sign(priv *ecdsa.PrivateKey, digest []byte, msg []byte, ek ed25519.PrivateKey) {
	r, s, _ := ecdsa.Sign(rand.Reader, priv, digest)
	_ = r
	_ = s
	asn1Sig, _ := ecdsa.SignASN1(rand.Reader, priv, digest)
	_ = asn1Sig
	_ = ed25519.Sign(ek, msg)
}

func verify(pub *ecdsa.PublicKey, digest []byte, r, s int, edPub ed25519.PublicKey, msg, sig []byte) bool {
	ok := ecdsa.Verify(pub, digest, nil, nil)
	_ = ok
	return ecdsa.VerifyASN1(pub, digest, sig) && ed25519.Verify(edPub, msg, sig)
}
