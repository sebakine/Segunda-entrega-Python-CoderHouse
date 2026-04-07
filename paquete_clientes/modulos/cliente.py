class Cliente:
    # Atributos de clase (compartidos por todos los objetos)
    empresa = "Cafetería Aurora"
    tipo_negocio = "Specialty Coffee"

    def __init__(self, nombre, email, telefono, saldo=0.0):
        # Atributos de instancia (únicos por objeto)
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.saldo = saldo

    def __str__(self):
        return (
            f"Cliente: {self.nombre}\n"
            f"Email:   {self.email}\n"
            f"Teléfono:{self.telefono}\n"
            f"Saldo:   ${self.saldo:,.0f}\n"
            f"Empresa: {Cliente.empresa} ({Cliente.tipo_negocio})"
        )

    # Método 1: agregar saldo
    def agregar_saldo(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser mayor a cero.")
        self.saldo += monto
        return f"Saldo actualizado: ${self.saldo:,.0f}"

    # Método 2: resumen compacto
    def resumen(self):
        return f"{self.nombre} | {self.email} | Saldo: ${self.saldo:,.0f}"
