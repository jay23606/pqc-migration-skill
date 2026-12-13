import java.security.KeyPairGenerator;
import java.security.spec.ECGenParameterSpec;

class ECGenSpec {
    void gen() throws Exception {
        ECGenParameterSpec spec = new ECGenParameterSpec("secp256r1");
    }
}
