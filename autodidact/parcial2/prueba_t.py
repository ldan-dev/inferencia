# prueba T con IC
import math


# --- FUNCIONES MATEMATICAS ---
def t_cdf(t_val, df):
    if df <= 0:
        return 0.0
    if t_val == 0:
        return 0.5

    def f(x):
        return math.pow(1.0 + (x * x) / df, -(df + 1) / 2.0)

    limit = math.atan(abs(t_val))
    h = limit / 100
    tot = sum(
        (1 if i == 0 or i == 100 else (4 if i % 2 != 0 else 2))
        * f(math.tan(i * h))
        * (1.0 + math.tan(i * h) ** 2)
        for i in range(101)
    )
    int_t = (h / 3.0) * tot
    h_inf = (math.pi / 2.0) / 100
    tot_inf = sum(
        (1 if i == 0 or i == 100 else (4 if i % 2 != 0 else 2))
        * (
            0
            if i * h_inf >= math.pi / 2
            else f(math.tan(i * h_inf)) * (1.0 + math.tan(i * h_inf) ** 2)
        )
        for i in range(101)
    )
    int_inf = (h_inf / 3.0) * tot_inf
    p_half = int_t / (2.0 * int_inf)
    return 0.5 + p_half if t_val > 0 else 0.5 - p_half


def inv_t(p, df):
    low, high = 0.0, 500.0
    for _ in range(40):
        mid = (low + high) / 2.0
        if t_cdf(mid, df) < p:
            low = mid
        else:
            high = mid
    return mid


def ingresar_lista(nombre):
    print("\n-- " + nombre + " --")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + " ('f' p/fin): ")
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
    return n, mean, math.sqrt(var), var


def main():
    print("=== PRUEBA t + INT CONFIANZA ===")
    print("1. Una Muestra")
    print("2. Dos Muestras (Var. Iguales)")
    print("3. Welch (Var. Desiguales)")
    print("4. Emparejadas (Antes/Desp)")
    try:
        tipo_form = int(input("Opcion: "))
        tipo_cola = int(input("Cola (1=Dos, 2=Der, 3=Izq): "))
        alfa = float(input("Alfa (ej 0.05): "))
    except:
        return

    # --- RECOLECCION DE DATOS (Igual a PRUEBA_T_V2) ---
    if tipo_form == 1:
        mu0 = float(input("mu0: "))
        if int(input("1. Resumidos 2. Crudos: ")) == 1:
            n, x_bar, s = (
                float(input("n: ")),
                float(input("x_bar: ")),
                float(input("s: ")),
            )
        else:
            n, x_bar, s, _ = ingresar_lista("Muestra")
    elif tipo_form in [2, 3]:
        D0 = float(input("D0 (Dif Hipotetica): "))
        if int(input("1. Resumidos 2. Crudos: ")) == 1:
            n1, x_bar1, var1 = (
                float(input("n1: ")),
                float(input("x_bar1: ")),
                float(input("Var 1 (s1^2): ")),
            )
            n2, x_bar2, var2 = (
                float(input("n2: ")),
                float(input("x_bar2: ")),
                float(input("Var 2 (s2^2): ")),
            )
        else:
            n1, x_bar1, _, var1 = ingresar_lista("Grupo 1")
            n2, x_bar2, _, var2 = ingresar_lista("Grupo 2")
    elif tipo_form == 4:
        mu_d = float(input("mu_d (Dif esperada): "))
        if int(input("1. Resumidos 2. Crudos: ")) == 1:
            n, d_bar, s_d = (
                float(input("n (pares): ")),
                float(input("d_bar: ")),
                float(input("s_d: ")),
            )
        else:
            n, d_bar, s_d, _ = ingresar_lista("Diferencias")

    # --- PROCEDIMIENTO ---
    print("\n" + "=" * 25)

    if tipo_form == 1:
        df = n - 1
        t_calc = (x_bar - mu0) / (s / math.sqrt(n))
    elif tipo_form == 2:
        df = n1 + n2 - 2
        Sp = math.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / df)
        t_calc = ((x_bar1 - x_bar2) - D0) / (Sp * math.sqrt((1 / n1) + (1 / n2)))
    elif tipo_form == 3:
        df = ((var1 / n1 + var2 / n2) ** 2) / (
            ((var1 / n1) ** 2) / (n1 - 1) + ((var2 / n2) ** 2) / (n2 - 1)
        )
        t_calc = ((x_bar1 - x_bar2) - D0) / math.sqrt(var1 / n1 + var2 / n2)
    elif tipo_form == 4:
        df = n - 1
        t_calc = (d_bar - mu_d) / (s_d / math.sqrt(n))

    if tipo_cola == 3:
        p_val = t_cdf(t_calc, df)
    elif tipo_cola == 2:
        p_val = 1.0 - t_cdf(t_calc, df)
    elif tipo_cola == 1:
        p_val = 2.0 * (1.0 - t_cdf(abs(t_calc), df))

    print("T_CALC = {:.4f}, df = {:.2f}".format(t_calc, df))
    print("P_VAL  = {:.5f}".format(p_val))
    if p_val <= alfa:
        print("--> SE RECHAZA H0")
    else:
        print("--> NO SE RECHAZA H0")

    # --- 7) INTERVALO DE CONFIANZA ---
    print("\n7) INTERVALO DE CONFIANZA {:.0f}%:".format((1 - alfa) * 100))
    t_crit = inv_t(1.0 - alfa / 2.0, df)
    print("t_crit (t_alfa/2, df) = {:.3f}".format(t_crit))

    if tipo_form == 1:
        E = t_crit * (s / math.sqrt(n))
        print("E = t * (s/sqrt(n)) = {:.4f}".format(E))
        print("IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))
    elif tipo_form == 2:
        E = t_crit * Sp * math.sqrt((1 / n1) + (1 / n2))
        print("E = t * Sp * sqrt(1/n1 + 1/n2) = {:.4f}".format(E))
        print(
            "IC = [{:.4f}, {:.4f}]".format((x_bar1 - x_bar2) - E, (x_bar1 - x_bar2) + E)
        )
    elif tipo_form == 3:
        E = t_crit * math.sqrt(var1 / n1 + var2 / n2)
        print("E = t * sqrt(s1^2/n1 + s2^2/n2) = {:.4f}".format(E))
        print(
            "IC = [{:.4f}, {:.4f}]".format((x_bar1 - x_bar2) - E, (x_bar1 - x_bar2) + E)
        )
    elif tipo_form == 4:
        E = t_crit * (s_d / math.sqrt(n))
        print("E = t * (s_d/sqrt(n)) = {:.4f}".format(E))
        print("IC = [{:.4f}, {:.4f}]".format(d_bar - E, d_bar + E))

    print("\n=== FIN (SCROLL ARRIBA ^) ===")


main()
