import unittest
from botiga import BotigaHacking

class TestBotigaHacking(unittest.TestCase):

    def setUp(self):
        """S'executa abans de cada test per preparar l'entorn"""
        self.arsenal = BotigaHacking()

    def test_afegir_gadget_inventari(self):
        self.arsenal.afegir_eina("Flipper Zero", "Radio Hacking", 169)
        self.assertTrue(self.arsenal.existeix_eina("Flipper Zero"))

    def test_comprar_gadget_elimina_stock(self):
        self.arsenal.afegir_eina("WiFi Pineapple", "Network Audit", 119)
        self.arsenal.comprar_eina("WiFi Pineapple")
        self.assertFalse(self.arsenal.existeix_eina("WiFi Pineapple"))

    def test_rebut_de_compra(self):
        self.arsenal.afegir_eina("Rubber Ducky", "HID Injection", 49)
        rebut = self.arsenal.comprar_eina("Rubber Ducky")
        self.assertEqual("Adquisició completada: Rubber Ducky per 49€.", rebut)

    def test_comprar_gadget_inexistent(self):
        with self.assertRaises(Exception):
            self.arsenal.comprar_eina("Hackers Movie DVD")

    # --- NOUS TESTS DE NIVELLS (DINS DE LA CLASSE) ---

    def test_afegir_exploit_nivell_alt(self):
        self.arsenal.afegir_eina("iOS Zero-Day", "Exploits", 5000, 5)
        self.assertTrue(self.arsenal.existeix_eina("iOS Zero-Day"))
        dades_eina = self.arsenal.inventari["iOS Zero-Day"]
        self.assertEqual(dades_eina['nivell'], 5)

    def test_compra_denegada_nivell_baix(self):
        # Primer afegim l'eina de nivell 5
        self.arsenal.afegir_eina("iOS Zero-Day", "Exploits", 5000, 5)
        # Verifiquem que llança PermissionError si som nivell 1
        with self.assertRaises(PermissionError):
            self.arsenal.comprar_eina("iOS Zero-Day", nivell_agent=1)

    def test_compra_permessa_nivell_alt(self):
        # Primer afegim l'eina
        self.arsenal.afegir_eina("iOS Zero-Day", "Exploits", 5000, 5)
        # Si som nivell 5, la compra ha de funcionar (no ha de donar error)
        missatge = self.arsenal.comprar_eina("iOS Zero-Day", nivell_agent=5)
        self.assertIn("Adquisició completada", missatge)

# SEMPRE AL FINAL DEL FITXER
if __name__ == '__main__':
    unittest.main()
