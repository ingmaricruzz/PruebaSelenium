from login_test import test_login_exitoso, test_login_invalido
from empresas_test import test_campos_obligatorios, test_crear_empresa

if __name__ == "__main__":
    print("🚀 INICIANDO SUITE DE PRUEBAS\n")

    test_login_invalido()
    test_login_exitoso()
    test_campos_obligatorios()
    test_crear_empresa()

    print("\n🏁 FIN DE PRUEBAS")