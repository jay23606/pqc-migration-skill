<?php
$priv = openssl_pkey_new(array("private_key_type" => OPENSSL_KEYTYPE_EC));
openssl_sign($data, $sig, $priv, OPENSSL_ALGO_SHA256);
