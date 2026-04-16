# F con IC
import math

# --- FUNCIONES MATEMATICAS ---
def std_norm_cdf(z):
    if z < 0: return 1.0 - std_norm_cdf(-z)
    b1, b2, b3, b4, b5 = 0.319381530, -0.356563782, 1.781477937, -1.821255978, 1.330274429
    p, c = 0.2316419, 0.39894228
    t = 1.0 / (1.0 + p * z)
    return 1.0 - c * math.exp(-z * z / 2.0) * t * (t * (t * (t * (t * b5 + b4) + b3) + b2) + b1)

def f_cdf(f_val, v1, v2):
    if f_val <= 0: return 0.0
    z_num = (1.0 - 2.0/(9.0*v2)) * math.pow(f_val, 1.0/3.0) - (1.0 - 2.0/(9.0*v1))
    z_den = math.sqrt(2.0/(9.0*v1) + (2.0/(9.0*v2)) * math.pow(f_val, 2.0/3.0))
    return std_norm_cdf(z_num / z_den)

def inv_f(p, v1, v2):
    # Busqueda binaria para F_critico
    low, high = 0.0, 2000.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if f_cdf(mid, v1, v2) < p: low = mid
        else: high = mid
    return mid

def ingresar_lista(nombre):
    print("\n-- " + nombre + " --")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + " ('f' p/fin): ")
        if val.lower() == 'f' or val == '': break
        try: datos.append(float(val)); i += 1
        except: pass
    n = len(datos)
    if n == 0: return 0, 0
    mean = sum(datos) / n
    var = sum((x - mean)**2 for x in datos) / (n - 1) if n > 1 else 0
    return n, var

def main():
    print("=== PRUEBA F + INT CONFIANZA ===")
    print("1. Dos Varianzas (Igualdad)")
    print("2. ANOVA (Sin IC)")
    print("3. Regresion (Sin IC)")
    try:
        tipo_form = int(input("Opcion (1-3): "))
        alfa = float(input("\nAlfa (ej 0.05): "))
    except: return

    if tipo_form == 1:
        print("1. Datos Resumidos\n2. Crudos")
        if int(input("Opcion: ")) == 1:
            n1 = float(input("n1 (Var Mayor): "))
            var1 = float(input("Var 1 (s1^2): "))
            n2 = float(input("n2 (Var Menor): "))
            var2 = float(input("Var 2 (s2^2): "))
        else:
            n1, var1 = ingresar_lista("Grupo 1")
            n2, var2 = ingresar_lista("Grupo 2")

    # --- Omitimos logica 2 y 3 para hacerlo corto aqui, es identico al PRUEBA_F_V3 ---

    # PROCEDIMIENTO
    if tipo_form == 1:
        v1, v2 = n1 - 1, n2 - 1
        f_calc = var1 / var2
        p_izq = f_cdf(f_calc, v1, v2)
        p_der = 1.0 - p_izq
        p_val = 2.0 * min(p_izq, p_der)

        print("\n--- RESUMEN PRUEBA HIPOTESIS ---")
        print("F_CALC = {:.4f}".format(f_calc))
        print("P_VAL  = {:.5f}".format(p_val))
        if p_val <= alfa: print("--> SE RECHAZA H0")
        else: print("--> NO SE RECHAZA H0")

        # --- 7) INTERVALO DE CONFIANZA ---
        print("\n7) INTERVALO DE CONFIANZA {:.0f}%:".format((1-alfa)*100))
        # Para F, se invierten los grados en la tabla
        F_crit_1 = inv_f(1.0 - alfa/2.0, v1, v2)
        F_crit_2 = inv_f(1.0 - alfa/2.0, v2, v1)
        
        print("F_alfa/2(v1,v2) = {:.3f}".format(F_crit_1))
        print("F_alfa/2(v2,v1) = {:.3f}".format(F_crit_2))
        
        L_inf = f_calc * (1.0 / F_crit_1)
        L_sup = f_calc * F_crit_2
        
        print("IC = [(s1^2/s2^2)*(1/F1), (s1^2/s2^2)*F2]")
        print("IC = [{:.4f}, {:.4f}]".format(L_inf, L_sup))
        if L_inf <= 1.0 <= L_sup:
            print("El 1 esta en el intervalo.")
            print("Varianzas posibles IGUALES.")
        else:
            print("El 1 NO esta en el intervalo.")
            print("Varianzas DIFERENTES.")

    print("\n=== FIN (SCROLL ARRIBA ^) ===")

main()