package main

import "crypto/ecdh"

func f(mlkem, x25519 []byte) { _ = combine(mlkem, ecdh.X25519()) /* ML-KEM hybrid */ }
