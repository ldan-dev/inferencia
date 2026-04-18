# prueba Z
import math

# --- FUNCION MATEMATICA PROPIA ---
def std_norm_cdf(z):
    if z < 0: return 1.0 - std_norm_cdf(-z)
    b1, b2, b3, b4, b5 = 0.319381530, -0.356563782, 1.781477937, -1.821255978, 1.330274429
    p, c = 0.2316419, 0.39894228
    t = 1.0 / (1.0 + p * z)
    return 1.0 - c * math.exp(-z * z / 2.0) * t * (t * (t * (t * (t * b5 + b4) + b3) + b2) + b1)

# --- BUSCADOR DE Z CRITICO ---
def inv_norm(p):
    low, high = -10.0, 10.0
    for _ in range(100):
        mid = (low + high) / 2.0
        if std_norm_cdf(mid) < p: low = mid
        else: high = mid
    return mid

def ingresar_lista(nombre):
    print("\n-- Lista: " + nombre + " --")
    print("Ingresa num. ('f' p/terminar):")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + ": ")
        if val.lower() == 'f' or val == '': break
        try:
            datos.append(float(val))
            i += 1
        except:
            print("Invalido.")
    
    n = len(datos)
    if n == 0: return 0, 0, 0
    mean = sum(datos) / n
    var = sum((x - mean)**2 for x in datos) / (n - 1) if n > 1 else 0
    std = math.sqrt(var)
    
    print("-> n = {:.0f}".format(n))
    print("-> x_bar = {:.4f}".format(mean))
    print("-> s = {:.4f}".format(std))
    print("-> s^2 = {:.4f}".format(var))
    return n, mean, std, var

def main():
    print("=== PRUEBA Z V2 (PRO) ===")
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

    # --- NOMBRES PARA IMPRIMIR ---
    nombres_pruebas = {1: "Una Media", 2: "Dos Medias", 3: "Una Proporcion", 4: "Dos Proporciones"}
    nombres_colas = {1: "Dos Colas", 2: "Cola Superior (Derecha)", 3: "Cola Inferior (Izquierda)"}

    # --- RECOLECCION DE DATOS ---
    if tipo_form == 1:
        print("\n¿Como tienes los datos?")
        print("1. Resumidos (x_bar, n, sig)")
        print("2. Crudos (Lista de nums)")
        opc_datos = int(input("Opcion: "))
        
        mu0 = float(input("Media poblacional (mu0): "))
        
        if opc_datos == 1:
            n = float(input("n: "))
            x_bar = float(input("x_bar: "))
            sigma = float(input("sigma poblacional: "))
        else:
            n, x_bar, s, var = ingresar_lista("Muestra")
            sig_in = input("\nsigma pobl (Enter para usar s): ")
            sigma = s if sig_in == '' else float(sig_in)
            
    elif tipo_form == 2:
        print("\n¿Como tienes los datos?")
        print("1. Resumidos")
        print("2. Crudos (Listas)")
        opc_datos = int(input("Opcion: "))
        
        D0 = float(input("Dif Hipotetica (D0, usual 0): "))
        
        if opc_datos == 1:
            print("- Muestra 1 -")
            n1 = float(input("n1: "))
            x_bar1 = float(input("x_bar1: "))
            var1 = float(input("Varianza 1 (sigma1^2): "))
            print("- Muestra 2 -")
            n2 = float(input("n2: "))
            x_bar2 = float(input("x_bar2: "))
            var2 = float(input("Varianza 2 (sigma2^2): "))
        else:
            n1, x_bar1, s1, var1_muestral = ingresar_lista("Grupo 1")
            v1_in = input("Var pobl 1 (Enter para usar s1^2): ")
            var1 = var1_muestral if v1_in == '' else float(v1_in)
            
            n2, x_bar2, s2, var2_muestral = ingresar_lista("Grupo 2")
            v2_in = input("Var pobl 2 (Enter para usar s2^2): ")
            var2 = var2_muestral if v2_in == '' else float(v2_in)
            
    elif tipo_form == 3:
        n = float(input("n (ensayos totales): "))
        x = float(input("x (exitos observados): "))
        p0 = float(input("Prop poblacional (p0): "))
        p_hat = x / n
        
    elif tipo_form == 4:
        print("- Muestra 1 -")
        n1 = float(input("n1: "))
        x1 = float(input("x1 (exitos): "))
        print("- Muestra 2 -")
        n2 = float(input("n2: "))
        x2 = float(input("x2 (exitos): "))
        p_hat1 = x1 / n1
        p_hat2 = x2 / n2
        p_hat_pool = (x1 + x2) / (n1 + n2)

    # --- PROCEDIMIENTO ---
    print("\n" + "="*25)
    print("PROCEDIMIENTO PASO A PASO")
    print("="*25)
    
    # 1) H0 y H1
    print("\n1) HIPOTESIS:")
    simbolo_h1 = "!=" if tipo_cola == 1 else ">" if tipo_cola == 2 else "<"
    if tipo_form == 1:
        print("H0: mu = {:.4f}".format(mu0))
        print("H1: mu {} {:.4f}".format(simbolo_h1, mu0))
    elif tipo_form == 2:
        print("H0: mu1 - mu2 = {:.4f}".format(D0))
        print("H1: mu1 - mu2 {} {:.4f}".format(simbolo_h1, D0))
    elif tipo_form == 3:
        print("H0: p = {:.4f}".format(p0))
        print("H1: p {} {:.4f}".format(simbolo_h1, p0))
    elif tipo_form == 4:
        print("H0: p1 = p2")
        print("H1: p1 {} p2".format(simbolo_h1))
        
    print("Tipo: Prueba Z para {}".format(nombres_pruebas[tipo_form]))
    print("      ({})".format(nombres_colas[tipo_cola]))

    # 2) Alfa
    print("\n2) ALFA:")
    print("Alfa = {:.4f}".format(alfa))

    # 3) Calculo Z
    print("\n3) CALCULO DE Z:")
    
    # --- DESGLOSE DE PROPORCIONES ---
    if tipo_form == 3:
        print("- Calculo de proporcion (p_hat):")
        print("  Form: p_hat = x / n")
        print("  Sust: p_hat = {:.0f} / {:.0f}".format(x, n))
        print("  Res : p_hat = {:.4f}\n".format(p_hat))
        
        error_est = math.sqrt((p0 * (1 - p0)) / n)
        z_calc = (p_hat - p0) / error_est
        print("- Calculo de Z:")
        print("  Form: Z = (p_hat - p0) / sqrt(p0(1-p0)/n)")
        print("  Sust: Z = ({:.4f} - {:.4f}) / sqrt(({:.4f}*{:.4f})/{:.0f})".format(p_hat, p0, p0, 1-p0, n))
        
    elif tipo_form == 4:
        print("- Calculo de proporciones individuales:")
        print("  Form: p_hat = x / n")
        print("  Sust: p1 = {:.0f}/{:.0f}, p2 = {:.0f}/{:.0f}".format(x1, n1, x2, n2))
        print("  Res : p1 = {:.4f}, p2 = {:.4f}".format(p_hat1, p_hat2))
        
        print("\n- Calculo de proporcion combinada:")
        print("  Form: p_hat = (x1 + x2) / (n1 + n2)")
        print("  Sust: p_hat = ({:.0f} + {:.0f}) / ({:.0f} + {:.0f})".format(x1, x2, n1, n2))
        print("  Res : p_hat = {:.4f}\n".format(p_hat_pool))
        
        error_est = math.sqrt(p_hat_pool * (1 - p_hat_pool) * ((1/n1) + (1/n2)))
        z_calc = (p_hat1 - p_hat2) / error_est
        print("- Calculo de Z:")
        print("  Form: Z = (p1 - p2) / sqrt(p(1-p)(1/n1+1/n2))")
        print("  Sust: Z = ({:.4f} - {:.4f}) / sqrt({:.4f}*{:.4f}*(1/{:.0f}+1/{:.0f}))".format(p_hat1, p_hat2, p_hat_pool, 1-p_hat_pool, n1, n2))

    elif tipo_form == 1:
        error_est = sigma / math.sqrt(n)
        z_calc = (x_bar - mu0) / error_est
        print("  Form: Z = (x_bar - mu0) / (sigma / sqrt(n))")
        print("  Sust: Z = ({:.4f} - {:.4f}) / ({:.4f} / sqrt({:.0f}))".format(x_bar, mu0, sigma, n))
        
    elif tipo_form == 2:
        error_est = math.sqrt((var1/n1) + (var2/n2))
        z_calc = ((x_bar1 - x_bar2) - D0) / error_est
        print("  Form: Z = [(x1-x2) - D0] / sqrt(v1/n1 + v2/n2)")
        print("  Sust: Z = [({:.4f} - {:.4f}) - {:.4f}] / sqrt({:.4f}/{:.0f} + {:.4f}/{:.0f})".format(x_bar1, x_bar2, D0, var1, n1, var2, n2))
        
    print("  Res : Z_CALC = {:.4f}".format(z_calc))

    # 4) P-value
    print("\n4) CALCULO DE P-VALUE:")
    if tipo_cola == 3:
        p_val = std_norm_cdf(z_calc)
        print("P(Z < {:.4f}) = {:.5f}".format(z_calc, p_val))
    elif tipo_cola == 2:
        p_val = 1.0 - std_norm_cdf(z_calc)
        print("P(Z > {:.4f}) = 1 - P(Z < {:.4f}) = {:.5f}".format(z_calc, z_calc, p_val))
    elif tipo_cola == 1:
        z_abs = abs(z_calc)
        p_val = 2.0 * (1.0 - std_norm_cdf(z_abs))
        print("2 * P(Z > |{:.4f}|) = 2 * {:.5f} = {:.5f}".format(z_calc, 1.0 - std_norm_cdf(z_abs), p_val))

    # 5) Comparacion
    print("\n5) COMPARACION:")
    if p_val <= alfa:
        print("{:.5f} <= {:.4f} (p_val <= Alfa)".format(p_val, alfa))
    else:
        print("{:.5f} > {:.4f} (p_val > Alfa)".format(p_val, alfa))

    # 6) Conclusion
    print("\n6) CONCLUSION:")
    if p_val <= alfa:
        print("--> SE RECHAZA H0")
        print("Existe evidencia estadistica")
        print("significativa al {:.0f}%".format((1-alfa)*100))
    else:
        print("--> NO SE RECHAZA H0")
        print("No existe evidencia")
        print("suficiente al {:.0f}%".format((1-alfa)*100))

    # ==========================================
    # 7) INTERVALO DE CONFIANZA (PASO A PASO)
    # ==========================================
    print("\n7) INTERVALO DE CONFIANZA {:.0f}%:".format((1-alfa)*100))
    
    print("- Grados de Libertad (df): N/A")
    z_crit = inv_norm(1.0 - alfa/2.0)
    print("- Calculo Z Critico:")
    print("  Z_(alfa/2) = Z_({:.4f}) = {:.4f}".format(alfa/2.0, z_crit))
    
    print("\n- Calculo del Margen de Error (E):")
    if tipo_form == 1:
        E = z_crit * (sigma / math.sqrt(n))
        print("  Form: E = Z_crit * (sigma / sqrt(n))")
        print("  Sust: E = {:.4f} * ({:.4f} / sqrt({:.0f}))".format(z_crit, sigma, n))
        print("  Res : E = {:.4f}".format(E))
        
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [x_bar - E, x_bar + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(x_bar, E, x_bar, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))
        
    elif tipo_form == 2:
        E = z_crit * math.sqrt((var1/n1) + (var2/n2))
        print("  Form: E = Z_crit * sqrt((v1/n1) + (v2/n2))")
        print("  Sust: E = {:.4f} * sqrt(({:.4f}/{:.0f}) + ({:.4f}/{:.0f}))".format(z_crit, var1, n1, var2, n2))
        print("  Res : E = {:.4f}".format(E))
        
        diff = x_bar1 - x_bar2
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [diff - E, diff + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(diff, E, diff, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
        
    elif tipo_form == 3:
        E = z_crit * math.sqrt((p_hat * (1 - p_hat)) / n)
        print("  Form: E = Z_crit * sqrt((p_hat * (1 - p_hat)) / n)")
        print("  Sust: E = {:.4f} * sqrt(({:.4f} * {:.4f}) / {:.0f})".format(z_crit, p_hat, 1-p_hat, n))
        print("  Res : E = {:.4f}".format(E))
        
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [p_hat - E, p_hat + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(p_hat, E, p_hat, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(p_hat - E, p_hat + E))
        
    elif tipo_form == 4:
        E = z_crit * math.sqrt((p_hat1*(1-p_hat1)/n1) + (p_hat2*(1-p_hat2)/n2))
        print("  Form: E = Z_crit * sqrt((p1*(1-p1)/n1) + (p2*(1-p2)/n2))")
        print("  Sust: E = {:.4f} * sqrt(({:.4f}*{:.4f}/{:.0f}) + ({:.4f}*{:.4f}/{:.0f}))".format(z_crit, p_hat1, 1-p_hat1, n1, p_hat2, 1-p_hat2, n2))
        print("  Res : E = {:.4f}".format(E))
        
        diff = p_hat1 - p_hat2
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [(p1-p2) - E, (p1-p2) + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(diff, E, diff, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
        
    print("\n\n==== FIN (SCROLL ARRIBA ^) ===")

main()