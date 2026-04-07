from paquete_clientes import Cliente

# Crear instancias de Cliente
c1 = Cliente("Ana López", "ana@email.com", "+56912345678", saldo=15000)
c2 = Cliente("Carlos Vega", "carlos@email.com", "+56987654321")

# Usar __str__
print("=== Cliente 1 ===")
print(c1)

print("\n=== Cliente 2 ===")
print(c2)

# Usar métodos propios
print("\n--- Agregar saldo a Carlos ---")
print(c2.agregar_saldo(20000))

print("\n--- Resumen de clientes ---")
print(c1.resumen())
print(c2.resumen())

# Atributos de clase (compartidos)
print(f"\nEmpresa: {Cliente.empresa} | Rubro: {Cliente.tipo_negocio}")
