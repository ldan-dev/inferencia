import math

# --- ALGORITMO PARA LA CURVA T-STUDENT (Sin librerias) ---
def t_cdf(t_val, df):
    if df <= 0: return 0.0
    if t_val == 0: return 0.5
    
    def f(x): return math.pow(1.0 + (x*x)/df, -(df+1)/2.0)
    
    limit = math.atan(abs(t_val))
    n_steps = 100
    h = limit / n_steps
    
    tot = 0.0
    for i in range(n_steps + 1):
        theta = i * h
        tan_t = math.tan(theta)
        y = f(tan_t) * (1.0 + tan_t*tan_t)
        w = 1 if i==0 or i==n_steps else (4 if i%2!=0 else 2)
        tot += w * y
    int_t = (h / 3.0) * tot
    
    h_inf = (math.pi / 2.0) / n_steps
    tot_inf = 0.0
    for i in range(n_steps + 1):
        theta = i * h_inf
        if theta >= math.pi/2.0: y = 0.0
        else:
            tan_t = math.tan(theta)
            y = f(tan_t) * (1.0 + tan_t*tan_t)
        w = 1 if i==0 or i==n_steps else (4 if i%2!=0 else 2)
        tot_inf += w * y
    int_inf = (h_inf / 3.0) * tot_inf
    
    p_half = int_t / (2.0 * int_inf)
    return 0.5 + p_half if t_val > 0 else 0.5 - p_half

# --- BUSCADOR DE T CRITICO ---
def inv_t(p, df):
    low, high = 0.0, 500.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if t_cdf(mid, df) < p: low = mid
        else: high = mid
    return mid

# --- LECTOR DE DATOS CRUDOS ---
def ingresar_lista(nombre):
    print("\n-- " + nombre + " --")
    print("Ingresa nums ('f' para fin):")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + ": ")
        if val.lower() == 'f' or val == '': break
        try:
            datos.append(float(val))
            i += 1
        except: pass
    
    n = len(datos)
    if n == 0: return 0, 0, 0, 0
    mean = sum(datos) / n
    var = sum((x - mean)**2 for x in datos) / (n - 1) if n > 1 else 0
    std = math.sqrt(var)
    
    print("-> n = {:.0f}".format(n))
    print("-> med = {:.4f}".format(mean))
    print("-> s = {:.4f}".format(std))
    print("-> s^2 = {:.4f}".format(var))
    return n, mean, std, var

# --- PROGRAMA PRINCIPAL ---
def main():
    print("=== PRUEBA t-STUDENT V3 (PRO) ===")
    print("1. Una Muestra")
    print("2. Dos Muestras (Var. Iguales)")
    print("3. Welch (Var. Desiguales)")
    print("4. Emparejadas (Antes/Desp)")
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

    nombres_pruebas = {1: "Una Muestra", 2: "Dos Muestras (Var Iguales)", 3: "Welch (Var Desiguales)", 4: "Muestras Emparejadas"}
    nombres_colas = {1: "Dos Colas", 2: "Cola Superior (Derecha)", 3: "Cola Inferior (Izquierda)"}

    # --- RECOLECCION DE DATOS ---
    if tipo_form == 1:
        mu0 = float(input("Media historica (mu0): "))
        print("\n1. Datos Resumidos\n2. Lista Cruda")
        opc = int(input("Opcion: "))
        if opc == 1:
            n = float(input("n: "))
            x_bar = float(input("Media (x_bar): "))
            s = float(input("Desviacion (s): "))
        else:
            n, x_bar, s, _ = ingresar_lista("Muestra")
            
    elif tipo_form == 2 or tipo_form == 3:
        D0 = float(input("Dif Hipotetica (D0, usual 0): "))
        print("\n1. Datos Resumidos\n2. Lista Cruda")
        opc = int(input("Opcion: "))
        if opc == 1:
            print("- Grupo 1 -")
            n1 = float(input("n1: "))
            x_bar1 = float(input("x_bar1: "))
            var1 = float(input("Varianza 1 (s1^2): "))
            print("- Grupo 2 -")
            n2 = float(input("n2: "))
            x_bar2 = float(input("x_bar2: "))
            var2 = float(input("Varianza 2 (s2^2): "))
        else:
            n1, x_bar1, _, var1 = ingresar_lista("Grupo 1")
            n2, x_bar2, _, var2 = ingresar_lista("Grupo 2")
            
    elif tipo_form == 4:
        mu_d = float(input("Dif esperada (mu_d, usual 0): "))
        print("\n1. Datos Resumidos\n2. Lista Diferencias")
        opc = int(input("Opcion: "))
        if opc == 1:
            n = float(input("n (pares): "))
            d_bar = float(input("Media de difs (d_bar): "))
            s_d = float(input("Desv de difs (s_d): "))
        else:
            n, d_bar, s_d, _ = ingresar_lista("Diferencias")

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
    elif tipo_form == 2 or tipo_form == 3:
        print("H0: mu1 - mu2 = {:.4f}".format(D0))
        print("H1: mu1 - mu2 {} {:.4f}".format(simbolo_h1, D0))
    elif tipo_form == 4:
        print("H0: mu_d = {:.4f}".format(mu_d))
        print("H1: mu_d {} {:.4f}".format(simbolo_h1, mu_d))

    print("Tipo: Prueba t para {}".format(nombres_pruebas[tipo_form]))
    print("      ({})".format(nombres_colas[tipo_cola]))

    # 2) Alfa
    print("\n2) ALFA:")
    print("Alfa = {:.4f}".format(alfa))

    # 3) Calculo df y t
    print("\n3) CALCULO DE GRADOS (df) Y t:")
    if tipo_form == 1:
        df = n - 1
        print("- Calculo de df:")
        print("  Form df: n - 1")
        print("  Sust df: {:.0f} - 1".format(n))
        print("  Res  df: {:.0f}".format(df))
        
        error_est = s / math.sqrt(n)
        t_calc = (x_bar - mu0) / error_est
        print("\n- Calculo de t:")
        print("  Form t : (x_bar - mu0) / (s / sqrt(n))")
        print("  Sust t : ({:.4f} - {:.4f}) / ({:.4f} / sqrt({:.0f}))".format(x_bar, mu0, s, n))
        print("  Res  t : {:.4f}".format(t_calc))
        
    elif tipo_form == 2:
        df = n1 + n2 - 2
        print("- Calculo de df:")
        print("  Form df: n1 + n2 - 2")
        print("  Sust df: {:.0f} + {:.0f} - 2".format(n1, n2))
        print("  Res  df: {:.0f}".format(df))
        
        Sp = math.sqrt(((n1-1)*var1 + (n2-1)*var2) / df)
        print("\n- Calculo de Desviacion Combinada (Sp):")
        print("  Form Sp: sqrt( [(n1-1)s1^2 + (n2-1)s2^2] / df )")
        print("  Sust Sp: sqrt( [({:.0f})({:.4f}) + ({:.0f})({:.4f})] / {:.0f} )".format(n1-1, var1, n2-1, var2, df))
        print("  Res  Sp: {:.4f}".format(Sp))
        
        error_est = Sp * math.sqrt((1/n1) + (1/n2))
        t_calc = ((x_bar1 - x_bar2) - D0) / error_est
        print("\n- Calculo de t:")
        print("  Form t : [(x1-x2) - D0] / [Sp * sqrt(1/n1 + 1/n2)]")
        print("  Sust t : ({:.4f} - {:.4f}) / ({:.4f} * sqrt(1/{:.0f} + 1/{:.0f}))".format(x_bar1, x_bar2, Sp, n1, n2))
        print("  Res  t : {:.4f}".format(t_calc))
        
    elif tipo_form == 3:
        num_df = (var1/n1 + var2/n2)**2
        den_df = ((var1/n1)**2)/(n1-1) + ((var2/n2)**2)/(n2-1)
        df = num_df / den_df
        print("- Calculo de df (Welch):")
        print("  Form df: (s1^2/n1 + s2^2/n2)^2 / [ ((s1^2/n1)^2)/(n1-1) + ((s2^2/n2)^2)/(n2-1) ]")
        print("  Sust df: ({:.4f}/{:.0f} + {:.4f}/{:.0f})^2 / [ (({:.4f}/{:.0f})^2)/{:.0f} + (({:.4f}/{:.0f})^2)/{:.0f} ]".format(
              var1, n1, var2, n2, var1, n1, n1-1, var2, n2, n2-1))
        print("  Res  df: {:.4f} (Se suele truncar al entero)".format(df))
        
        error_est = math.sqrt(var1/n1 + var2/n2)
        t_calc = ((x_bar1 - x_bar2) - D0) / error_est
        print("\n- Calculo de t:")
        print("  Form t : [(x1-x2) - D0] / sqrt(s1^2/n1 + s2^2/n2)")
        print("  Sust t : ({:.4f} - {:.4f}) / sqrt({:.4f}/{:.0f} + {:.4f}/{:.0f})".format(x_bar1, x_bar2, var1, n1, var2, n2))
        print("  Res  t : {:.4f}".format(t_calc))
        
    elif tipo_form == 4:
        df = n - 1
        print("- Calculo de df:")
        print("  Form df: n - 1")
        print("  Sust df: {:.0f} - 1".format(n))
        print("  Res  df: {:.0f}".format(df))
        
        error_est = s_d / math.sqrt(n)
        t_calc = (d_bar - mu_d) / error_est
        print("\n- Calculo de t:")
        print("  Form t : (d_bar - mu_d) / (s_d / sqrt(n))")
        print("  Sust t : ({:.4f} - {:.4f}) / ({:.4f} / sqrt({:.0f}))".format(d_bar, mu_d, s_d, n))
        print("  Res  t : {:.4f}".format(t_calc))

    # 4) P-value
    print("\n4) CALCULO DE P-VALUE:")
    if tipo_cola == 3:
        p_val = round(t_cdf(t_calc, df), 5)
        print("P(T < {:.4f}) = {:.5f}".format(t_calc, p_val))
    elif tipo_cola == 2:
        p_val = round(1.0 - t_cdf(t_calc, df), 5)
        print("P(T > {:.4f}) = 1 - P(T < {:.4f}) = {:.5f}".format(t_calc, t_calc, p_val))
    elif tipo_cola == 1:
        t_abs = abs(t_calc)
        # Redondeo previo para evitar la incongruencia visual en la multiplicacion
        tail_val = round(1.0 - t_cdf(t_abs, df), 5)
        p_val = 2.0 * tail_val
        print("2 * P(T > |{:.4f}|) = 2 * {:.5f} = {:.5f}".format(t_calc, tail_val, p_val))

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
    print("\n==========================================")
    print("7) INTERVALO DE CONFIANZA {:.0f}%:".format((1-alfa)*100))
    print("==========================================")
    
    print("- Grados de Libertad (df): {:.4f}".format(df))
    t_crit = inv_t(1.0 - alfa/2.0, df)
    print("- Calculo t Critico:")
    print("  t_(alfa/2, df) = t_({:.4f}, {:.4f}) = {:.4f}".format(alfa/2.0, df, t_crit))

    print("\n- Calculo del Margen de Error (E):")
    if tipo_form == 1:
        E = t_crit * (s / math.sqrt(n))
        print("  Form: E = t_crit * (s / sqrt(n))")
        print("  Sust: E = {:.4f} * ({:.4f} / sqrt({:.0f}))".format(t_crit, s, n))
        print("  Res : E = {:.4f}".format(E))
        
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [x_bar - E, x_bar + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(x_bar, E, x_bar, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))
        
    elif tipo_form == 2:
        E = t_crit * Sp * math.sqrt((1/n1) + (1/n2))
        print("  Form: E = t_crit * Sp * sqrt((1/n1) + (1/n2))")
        print("  Sust: E = {:.4f} * {:.4f} * sqrt((1/{:.0f}) + (1/{:.0f}))".format(t_crit, Sp, n1, n2))
        print("  Res : E = {:.4f}".format(E))
        
        diff = x_bar1 - x_bar2
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [(x1-x2) - E, (x1-x2) + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(diff, E, diff, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
        
    elif tipo_form == 3:
        E = t_crit * math.sqrt(var1/n1 + var2/n2)
        print("  Form: E = t_crit * sqrt((s1^2/n1) + (s2^2/n2))")
        print("  Sust: E = {:.4f} * sqrt(({:.4f}/{:.0f}) + ({:.4f}/{:.0f}))".format(t_crit, var1, n1, var2, n2))
        print("  Res : E = {:.4f}".format(E))
        
        diff = x_bar1 - x_bar2
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [(x1-x2) - E, (x1-x2) + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(diff, E, diff, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
        
    elif tipo_form == 4:
        E = t_crit * (s_d / math.sqrt(n))
        print("  Form: E = t_crit * (s_d / sqrt(n))")
        print("  Sust: E = {:.4f} * ({:.4f} / sqrt({:.0f}))".format(t_crit, s_d, n))
        print("  Res : E = {:.4f}".format(E))
        
        print("\n- Calculo del Intervalo (IC):")
        print("  Form: IC = [d_bar - E, d_bar + E]")
        print("  Sust: IC = [{:.4f} - {:.4f}, {:.4f} + {:.4f}]".format(d_bar, E, d_bar, E))
        print("  Res : IC = [{:.4f}, {:.4f}]".format(d_bar - E, d_bar + E))

    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n===== FIN (SCROLL ARRIBA ^) ===")

main()