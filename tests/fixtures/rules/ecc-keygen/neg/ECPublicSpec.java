import java.security.spec.ECPublicKeySpec;

class ECPublicSpec {
    ECPublicKeySpec wrap(java.security.spec.ECPoint point, java.security.spec.ECParameterSpec params) {
        return new ECPublicKeySpec(point, params);
    }
}
