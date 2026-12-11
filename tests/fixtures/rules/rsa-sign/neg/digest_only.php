<?php
$digest = hash("sha256", $data);
$ok = openssl_digest($data, "sha256");
