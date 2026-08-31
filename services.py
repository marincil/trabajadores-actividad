def procesar_liquidacion_nomina(peticion, empleados_bd):
    """
    Recibe la petición de nómina y la base de datos de empleados.
    Calcula el pago de cada trabajador aplicando las reglas de negocio
    (horas extras, deducciones de ley y auxilio de transporte) y
    lleva el acumulado total que necesita pagar la empresa.
    """
    total_nomina_empresa = 0.0
    detalle_pagos = []

    for trabajador in peticion.trabajadores:

        if trabajador.documento not in empleados_bd:
            raise ValueError(f"El empleado {trabajador.documento} no existe en la base de datos")

        salario_hora = empleados_bd[trabajador.documento]["salario_hora"]

        if trabajador.horas_trabajadas > 160:
            horas_extra = trabajador.horas_trabajadas - 160
            pago_horas_normales = 160 * salario_hora
            pago_horas_extra = horas_extra * salario_hora * 1.25
            salario_base = pago_horas_normales + pago_horas_extra
        else:
            salario_base = trabajador.horas_trabajadas * salario_hora

      
        if trabajador.tipo_contrato.upper() == "FIJO":
            deduccion = salario_base * 0.08
        else:
            deduccion = 0.0
        salario_con_deduccion = salario_base - deduccion
        auxilio_transporte = 162000 if salario_con_deduccion < 2000000 else 0
        total_a_pagar = salario_con_deduccion + auxilio_transporte
        total_nomina_empresa += total_a_pagar
        detalle_pagos.append({
            "documento": trabajador.documento,
            "total_a_pagar": total_a_pagar
        })
    return {
        "total_nomina_empresa": total_nomina_empresa,
        "detalle_pagos": detalle_pagos
    }
