import json

# ==========================================
# 1. VALIDADOR DE DATOS (Cumple SRP)
# ==========================================
class ValidadorTransaccion:
    """Responsable únicamente de verificar que los datos de entrada sean correctos."""

    def validar(self, cliente, monto):
        if not cliente.strip():
            return False, "Error: El nombre del cliente está vacío."

        if monto <= 0:
            return False, "Error: El monto debe ser mayor que cero."

        return True, "Validación completada correctamente."


# ==========================================
# 2. LÓGICA DE NEGOCIO (Cumple SRP)
# ==========================================
class CalculadoraDescuento:
    """Responsable únicamente de aplicar las reglas comerciales."""

    def calcular(self, monto):
        if monto >= 1000000:
            descuento = monto * 0.10
        elif monto >= 500000:
            descuento = monto * 0.05
        else:
            descuento = 0

        total = monto - descuento
        return descuento, total


# ==========================================
# 3. JERARQUÍA DE REPORTES (Cumple OCP)
# ==========================================
class ReporteBase:

    def generar(self, cliente, monto, descuento, total, estado):
        raise NotImplementedError("Debe implementar este método.")


class ReporteTexto(ReporteBase):

    def generar(self, cliente, monto, descuento, total, estado):

        reporte = f"""
==============================
      REPORTE DE VENTA
==============================
Cliente: {cliente}
Monto original: ${monto:,.2f}
Descuento: ${descuento:,.2f}
Total a pagar: ${total:,.2f}
Estado: {estado}
==============================
"""

        return reporte


class ReporteJSON(ReporteBase):

    def generar(self, cliente, monto, descuento, total, estado):

        datos = {
            "metadata": {
                "estado_proceso": "EXITOSO",
                "mensaje": "Transacción procesada correctamente."
            },
            "transaccion": {
                "cliente": cliente,
                "monto_original": monto,
                "descuento_aplicado": descuento,
                "total_a_pagar": total,
                "estado": estado
            }
        }

        return json.dumps(datos, indent=4, ensure_ascii=False)


# ==========================================
# 4. ORQUESTADOR PRINCIPAL
# ==========================================
class GestorTransaccionPrincipal:

    def __init__(self, validador, calculadora):
        self.validador = validador
        self.calculadora = calculadora

    def procesar_transaccion(self, cliente, monto, generador_reporte):

        valido, mensaje = self.validador.validar(cliente, monto)

        if not valido:
            print("\n", mensaje)
            return

        descuento, total = self.calculadora.calcular(monto)
        estado = "APROBADA"

        reporte = generador_reporte.generar(
            cliente,
            monto,
            descuento,
            total,
            estado
        )

        print("\n")
        print(reporte)


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================
def main():

    validador = ValidadorTransaccion()
    calculadora = CalculadoraDescuento()

    gestor = GestorTransaccionPrincipal(
        validador,
        calculadora
    )

    print("=" * 40)
    print(" SISTEMA DE PROCESAMIENTO DE TRANSACCIONES ")
    print("=" * 40)

    cliente = input("Ingrese el nombre del cliente: ")

    while True:
        try:
            monto = float(input("Ingrese el monto de la transacción: "))
            break
        except ValueError:
            print("Debe ingresar un número válido.")

    print("\nSeleccione el tipo de reporte")
    print("1. Reporte en Texto")
    print("2. Reporte en JSON")

    opcion = input("Opción: ")

    if opcion == "1":
        reporte = ReporteTexto()
    else:
        reporte = ReporteJSON()

    gestor.procesar_transaccion(cliente, monto, reporte)


if __name__ == "__main__":
    main()