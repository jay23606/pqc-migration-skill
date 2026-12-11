package main

import "crypto/ecdh"

func f() { _, _ = ecdh.P256().GenerateKey(nil) }
