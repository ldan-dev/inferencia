# z con IC
import math


# --- FUNCIONES MATEMATICAS ---
def std_norm_cdf(z):
    if z < 0:
        return 1.0 - std_norm_cdf(-z)
    b1, b2, b3, b4, b5 = (
        0.319381530,
        -0.356563782,
        1.781477937,
        -1.821255978,
        1.330274429,
    )
    p, c = 0.2316419, 0.39894228
    t = 1.0 / (1.0 + p * z)
    return 1.0 - c * math.exp(-z * z / 2.0) * t * (
        t * (t * (t * (t * b5 + b4) + b3) + b2) + b1
    )


def inv_norm(p):
    # Busqueda binaria para encontrar el Z critico
    low, high = 0.0, 10.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if std_norm_cdf(mid) < p:
            low = mid
        else:
            high = mid
    return mid


def ingresar_lista(nombre):
    print("\n-- Lista: " + nombre + " --")
    print("Ingresa num. ('f' p/terminar):")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + ": ")
        if val.lower() == "f" or val == "":
            break
        try:
            datos.append(float(val))
            i += 1
        except:
            pass

    n = len(datos)
    if n == 0:
        return 0, 0, 0, 0
    mean = sum(datos) / n
    var = sum((x - mean) ** 2 for x in datos) / (n - 1) if n > 1 else 0
    std = math.sqrt(var)
    return n, mean, std, var


def main():
    print("=== PRUEBA Z + INT CONFIANZA ===")
    print("1. Una Media")
    print("2. Dos Medias")
    print("3. Una Proporcion")
    print("4. Dos Proporciones")
    try:
        tipo_form = int(input("Opcion (1-4): "))
        print("\n--- COLA (H1) ---")
        print("1. Dos Colas (!=)")
        print("2. Derecha (>)")
        print("3. Izquierda (<)")
        tipo_cola = int(input("Opcion (1-3): "))
        alfa = float(input("\nAlfa (ej 0.05): "))
    except:
        return

    # --- RECOLECCION DE DATOS ---
    if tipo_form == 1:
        mu0 = float(input("Media poblacional (mu0): "))
        print("1. Datos Resumidos\n2. Crudos")
        if int(input("Opcion: ")) == 1:
            n = float(input("n: "))
            x_bar = float(input("x_bar: "))
            sigma = float(input("sigma poblacional: "))
        else:
            n, x_bar, s, var = ingresar_lista("Muestra")
            sig_in = input("\nsigma pobl (Enter usa s): ")
            sigma = s if sig_in == "" else float(sig_in)

    elif tipo_form == 2:
        D0 = float(input("Dif Hipotetica (D0, usual 0): "))
        print("1. Datos Resumidos\n2. Crudos")
        if int(input("Opcion: ")) == 1:
            n1 = float(input("n1: "))
            x_bar1 = float(input("x_bar1: "))
            var1 = float(input("Var 1 (sigma1^2): "))
            n2 = float(input("n2: "))
            x_bar2 = float(input("x_bar2: "))
            var2 = float(input("Var 2 (sigma2^2): "))
        else:
            n1, x_bar1, _, var1_m = ingresar_lista("Grupo 1")
            v1_in = input("Var pobl 1 (Enter usa s1^2): ")
            var1 = var1_m if v1_in == "" else float(v1_in)
            n2, x_bar2, _, var2_m = ingresar_lista("Grupo 2")
            v2_in = input("Var pobl 2 (Enter usa s2^2): ")
            var2 = var2_m if v2_in == "" else float(v2_in)

    elif tipo_form == 3:
        n = float(input("n (ensayos totales): "))
        x = float(input("x (exitos observados): "))
        p0 = float(input("Prop poblacional (p0): "))
        p_hat = x / n

    elif tipo_form == 4:
        n1 = float(input("n1: "))
        x1 = float(input("x1 (exitos): "))
        n2 = float(input("n2: "))
        x2 = float(input("x2 (exitos): "))
        p_hat1 = x1 / n1
        p_hat2 = x2 / n2
        p_hat_pool = (x1 + x2) / (n1 + n2)

    # --- PROCEDIMIENTO ---
    print("\n" + "=" * 25)
    print("PROCEDIMIENTO PASO A PASO")

    # 1-6 (Omitidos los prints redundantes para no hacer el codigo inmenso, asume que es igual a V2)
    # Aqui se calcula Z
    if tipo_form == 1:
        z_calc = (x_bar - mu0) / (sigma / math.sqrt(n))
    elif tipo_form == 2:
        z_calc = ((x_bar1 - x_bar2) - D0) / math.sqrt((var1 / n1) + (var2 / n2))
    elif tipo_form == 3:
        z_calc = (p_hat - p0) / math.sqrt((p0 * (1 - p0)) / n)
    elif tipo_form == 4:
        z_calc = (p_hat1 - p_hat2) / math.sqrt(
            p_hat_pool * (1 - p_hat_pool) * ((1 / n1) + (1 / n2))
        )

    # P-value calculation
    if tipo_cola == 3:
        p_val = std_norm_cdf(z_calc)
    elif tipo_cola == 2:
        p_val = 1.0 - std_norm_cdf(z_calc)
    elif tipo_cola == 1:
        p_val = 2.0 * (1.0 - std_norm_cdf(abs(z_calc)))

    print("\n--- RESUMEN PRUEBA HIPOTESIS ---")
    print("Z_CALC = {:.4f}".format(z_calc))
    print("P_VAL  = {:.5f}".format(p_val))
    if p_val <= alfa:
        print("--> SE RECHAZA H0")
    else:
        print("--> NO SE RECHAZA H0")

    # --- 7) INTERVALO DE CONFIANZA ---
    print("\n7) INTERVALO DE CONFIANZA {:.0f}%:".format((1 - alfa) * 100))
    z_crit = inv_norm(1.0 - alfa / 2.0)
    print("Z critico (Z_alfa/2) = {:.3f}".format(z_crit))

    if tipo_form == 1:
        E = z_crit * (sigma / math.sqrt(n))
        print("E = Z * (sigma / sqrt(n)) = {:.4f}".format(E))
        print("IC = [x_bar - E, x_bar + E]")
        print("IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))

    elif tipo_form == 2:
        E = z_crit * math.sqrt((var1 / n1) + (var2 / n2))
        print("E = Z * sqrt(v1/n1 + v2/n2) = {:.4f}".format(E))
        diff = x_bar1 - x_bar2
        print("IC = [diff - E, diff + E]")
        print("IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))

    elif tipo_form == 3:
        E = z_crit * math.sqrt((p_hat * (1 - p_hat)) / n)
        print("E = Z * sqrt(p_hat(1-p_hat)/n) = {:.4f}".format(E))
        print("IC = [p_hat - E, p_hat + E]")
        print("IC = [{:.4f}, {:.4f}]".format(p_hat - E, p_hat + E))

    elif tipo_form == 4:
        # Nota: La diapositiva 19 enseña que no se usa p_hat_pool para IC
        E = z_crit * math.sqrt(
            (p_hat1 * (1 - p_hat1) / n1) + (p_hat2 * (1 - p_hat2) / n2)
        )
        print("E = Z * sqrt( p1(1-p1)/n1 + p2(1-p2)/n2 )")
        print("E = {:.4f}".format(E))
        diff = p_hat1 - p_hat2
        print("IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))

    print("\n=== FIN (SCROLL ARRIBA ^) ===")


main()
