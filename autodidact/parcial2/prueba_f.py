import math

# --- FUNCIONES MATEMATICAS PROPIAS ---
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
    z = z_num / z_den
    return std_norm_cdf(z)

def inv_f(p, v1, v2):
    low, high = 0.0, 2000.0
    for _ in range(60):
        mid = (low + high) / 2.0
        if f_cdf(mid, v1, v2) < p: low = mid
        else: high = mid
    return mid

# --- LECTORES DE DATOS ---
def ingresar_lista(nombre):
    print("\n-- " + nombre + " --")
    print("Ingresa nums ('f' para fin):")
    datos = []
    i = 1
    while True:
        val = input("Dato " + str(i) + ": ")
        if val.lower() == 'f' or val == '': break
        try: datos.append(float(val)); i += 1
        except: pass
    n = len(datos)
    if n == 0: return 0, 0
    mean = sum(datos) / n
    var = sum((x - mean)**2 for x in datos) / (n - 1) if n > 1 else 0
    return n, var

def ingresar_anova(k):
    n_tot = 0
    grand_sum = 0
    grupos = []
    for i in range(int(k)):
        print("\n-- Grupo " + str(i+1) + " --")
        datos = []
        j = 1
        while True:
            val = input("Dato " + str(j) + " ('f' fin): ")
            if val.lower() == 'f' or val == '': break
            try: datos.append(float(val)); j += 1
            except: pass
        n_i = len(datos)
        if n_i > 0:
            mean_i = sum(datos)/n_i
            var_i = sum((x-mean_i)**2 for x in datos)/(n_i-1) if n_i>1 else 0
            grupos.append((n_i, mean_i, var_i))
            n_tot += n_i
            grand_sum += sum(datos)
    
    grand_mean = grand_sum / n_tot if n_tot > 0 else 0
    SSB = sum(g[0] * (g[1] - grand_mean)**2 for g in grupos)
    SSW = sum((g[0] - 1) * g[2] for g in grupos)
    return n_tot, SSB, SSW

def ingresar_regresion():
    print("\n-- Pares (X, Y) --")
    x_vals, y_vals = [], []
    i = 1
    while True:
        vx = input("X" + str(i) + " ('f' fin): ")
        if vx.lower() == 'f' or vx == '': break
        vy = input("Y" + str(i) + ": ")
        try: x_vals.append(float(vx)); y_vals.append(float(vy)); i += 1
        except: pass
    n = len(x_vals)
    if n < 2: return 0, 0, 0
    mean_x = sum(x_vals)/n
    mean_y = sum(y_vals)/n
    SS_xx = sum((x - mean_x)**2 for x in x_vals)
    SS_yy = sum((y - mean_y)**2 for y in y_vals)
    SS_xy = sum((x_vals[j] - mean_x)*(y_vals[j] - mean_y) for j in range(n))
    
    beta1 = SS_xy / SS_xx if SS_xx != 0 else 0
    SSR = beta1 * SS_xy
    SSE = SS_yy - SSR
    return n, SSR, SSE

# --- PROGRAMA PRINCIPAL ---
def main():
    print("=== PRUEBA F V5 (PRO EXACTO) ===")
    print("1. Dos Varianzas (Igualdad)")
    print("2. ANOVA (1 Factor)")
    print("3. Regresion (Global)")
    try:
        tipo_form = int(input("Opcion (1-3): "))
        alfa = float(input("\nAlfa (ej 0.05): "))
    except: return

    tipo_cola = 2 
    nombres_pruebas = {1: "Igualdad de Varianzas", 2: "Significancia ANOVA", 3: "Significancia de Regresion"}
    
    # --- RECOLECCION DE DATOS ---
    if tipo_form == 1:
        print("\n--- COLA (H1) ---")
        print("1. Dos Colas (!=) [Sugerido]")
        print("2. Cola Derecha (>)")
        print("3. Cola Izquierda (<)")
        tipo_cola = int(input("Opcion (1-3): "))
        nombres_colas = {1: "Dos Colas", 2: "Cola Superior", 3: "Cola Inferior"}
        cola_str = nombres_colas[tipo_cola]
        
        print("\n1. Datos Resumidos\n2. Listas Crudas")
        if int(input("Opcion: ")) == 1:
            n1 = float(input("n1 (Var Mayor): "))
            var1 = float(input("Var 1 (s1^2): "))
            n2 = float(input("n2 (Var Menor): "))
            var2 = float(input("Var 2 (s2^2): "))
        else:
            n1, var1 = ingresar_lista("Grupo 1 (Mayor Var)")
            n2, var2 = ingresar_lista("Grupo 2 (Menor Var)")
            
    elif tipo_form == 2:
        cola_str = "Cola Superior"
        k = float(input("\nk (Num de grupos): "))
        
        print("\n--- AVISO DE TRAMPA ---")
        print("1. Tengo el N Total")
        print("2. Tengo 'n' por modelo (multiplica)")
        if int(input("Opcion: ")) == 1:
            N_tot = float(input("N (Total obs. suma): "))
        else:
            N_tot = k * float(input("n por modelo: "))
            print("-> N Total calculado: {:.0f}".format(N_tot))
            
        print("\n1. Cuadrados Medios (MSB/W)")
        print("2. Sumas de Cuadrados (SSB/W)")
        print("3. Datos Crudos (Tablas)")
        opc_ms = int(input("Opcion (1-3): "))
        
        if opc_ms == 1:
            MSB = float(input("MSB (Entre/Señal): "))
            MSW = float(input("MSW (Dentro/Ruido): "))
        elif opc_ms == 2:
            SSB = float(input("SSB (Suma Cuad Entre): "))
            SSW = float(input("SSW (Suma Cuad Dentro): "))
        elif opc_ms == 3:
            N_tot, SSB, SSW = ingresar_anova(k)
            opc_ms = 2
            
        v1, v2 = k - 1, N_tot - k
        if opc_ms == 2:
            MSB = SSB / v1 if v1 > 0 else 0
            MSW = SSW / v2 if v2 > 0 else 0
        
    elif tipo_form == 3:
        cola_str = "Cola Superior"
        k = float(input("\nk (Num vars predictoras): "))
        n = float(input("n (Total observaciones): "))
        
        print("\n1. Cuadrados Medios (MSR/E)")
        print("2. Sumas de Cuadrados (SSR/E)")
        print("3. Datos Crudos (Pares X,Y)")
        opc_ms = int(input("Opcion (1-3): "))
        
        if opc_ms == 1:
            MSR = float(input("MSR (Media Regresion): "))
            MSE = float(input("MSE (Media Error): "))
        elif opc_ms == 2:
            SSR = float(input("SSR (Suma Cuad Reg): "))
            SSE = float(input("SSE (Suma Cuad Err): "))
        elif opc_ms == 3:
            print("(Modo: Regresion Simple k=1)")
            k = 1.0 
            n, SSR, SSE = ingresar_regresion()
            opc_ms = 2
            
        v1, v2 = k, n - k - 1
        if opc_ms == 2:
            MSR = SSR / v1 if v1 > 0 else 0
            MSE = SSE / v2 if v2 > 0 else 0

    # --- PROCEDIMIENTO ---
    print("\n" + "="*25)
    print("PROCEDIMIENTO PASO A PASO")
    print("="*25)
    
    # 1) H0 y H1
    print("\n1) HIPOTESIS:")
    if tipo_form == 1:
        simbolo = "!=" if tipo_cola == 1 else ">" if tipo_cola == 2 else "<"
        print("H0: var1 = var2")
        print("H1: var1 {} var2".format(simbolo))
    elif tipo_form == 2:
        h0_str = " = ".join(["mu" + str(i+1) for i in range(int(k))])
        print("H0: {} (Todas iguales)".format(h0_str))
        print("H1: Al menos una media es DIFERENTE")
    elif tipo_form == 3:
        h0_str = " = ".join(["B" + str(i+1) for i in range(int(k))])
        print("H0: {} = 0".format(h0_str))
        print("H1: Al menos un Bi != 0")
        
    print("Tipo: Prueba F para {}".format(nombres_pruebas[tipo_form]))
    print("      ({})".format(cola_str))

    # 2) Alfa
    print("\n2) ALFA:")
    print("Alfa = {:.4f}".format(alfa))

    # 3) Calculo F y DF
    print("\n3) ESTADISTICO Y GRADOS (df):")
    if tipo_form == 1:
        v1 = n1 - 1
        v2 = n2 - 1
        print("- Grados de Libertad:")
        print("  Form: df1 = n1 - 1, df2 = n2 - 1")
        print("  Sust: df1 = {:.0f} - 1, df2 = {:.0f} - 1".format(n1, n2))
        print("  Res : df1 = {:.0f}, df2 = {:.0f}".format(v1, v2))
        
        f_calc = var1 / var2
        print("\n- Calculo de F:")
        print("  Form: F = s1^2 / s2^2")
        print("  Sust: F = {:.4f} / {:.4f}".format(var1, var2))
        print("  Res : F_CALC = {:.4f}".format(f_calc))
        ratio_ic = f_calc
        
    elif tipo_form == 2:
        print("- Grados de Libertad:")
        print("  Form: df1(Entre) = k - 1, df2(Dentro) = N - k")
        print("  Sust: df1 = {:.0f} - 1, df2 = {:.0f} - {:.0f}".format(k, N_tot, k))
        print("  Res : df1 = {:.0f}, df2 = {:.0f}".format(v1, v2))
        
        if opc_ms == 2:
            print("\n- Cuadrados Medios (MS):")
            print("  Form: MSB = SSB / df1")
            print("  Sust: MSB = {:.4f} / {:.0f}".format(SSB, v1))
            print("  Res : MSB = {:.4f}".format(MSB))
            print("  Form: MSW = SSW / df2")
            print("  Sust: MSW = {:.4f} / {:.0f}".format(SSW, v2))
            print("  Res : MSW = {:.4f}".format(MSW))
            
        f_calc = MSB / MSW if MSW != 0 else 0
        print("\n- Calculo de F:")
        print("  Form: F = MSB / MSW")
        print("  Sust: F = {:.4f} / {:.4f}".format(MSB, MSW))
        print("  Res : F_CALC = {:.4f}".format(f_calc))
        ratio_ic = f_calc
        
    elif tipo_form == 3:
        print("- Grados de Libertad:")
        print("  Form: df1(Reg) = k, df2(Err) = n - k - 1")
        print("  Sust: df1 = {:.0f}, df2 = {:.0f} - {:.0f} - 1".format(k, n, k))
        print("  Res : df1 = {:.0f}, df2 = {:.0f}".format(v1, v2))
        
        if opc_ms == 2:
            print("\n- Cuadrados Medios (MS):")
            print("  Form: MSR = SSR / df1")
            print("  Sust: MSR = {:.4f} / {:.0f}".format(SSR, v1))
            print("  Res : MSR = {:.4f}".format(MSR))
            print("  Form: MSE = SSE / df2")
            print("  Sust: MSE = {:.4f} / {:.0f}".format(SSE, v2))
            print("  Res : MSE = {:.4f}".format(MSE))
            
        f_calc = MSR / MSE if MSE != 0 else 0
        print("\n- Calculo de F:")
        print("  Form: F = MSR / MSE")
        print("  Sust: F = {:.4f} / {:.4f}".format(MSR, MSE))
        print("  Res : F_CALC = {:.4f}".format(f_calc))
        ratio_ic = f_calc

    # 4) P-value
    print("\n4) CALCULO DE P-VALUE:")
    if tipo_form == 2 or tipo_form == 3 or tipo_cola == 2:
        p_val = 1.0 - f_cdf(f_calc, v1, v2)
        print("P(F > {:.4f}) = {:.5f}".format(f_calc, p_val))
    elif tipo_cola == 3:
        p_val = f_cdf(f_calc, v1, v2)
        print("P(F < {:.4f}) = {:.5f}".format(f_calc, p_val))
    elif tipo_cola == 1:
        p_izq = f_cdf(f_calc, v1, v2)
        p_der = 1.0 - p_izq
        p_val = 2.0 * min(p_izq, p_der)
        if f_calc >= 1: print("2 * P(F > {:.4f}) = 2 * {:.5f} = {:.5f}".format(f_calc, p_der, p_val))
        else: print("2 * P(F < {:.4f}) = 2 * {:.5f} = {:.5f}".format(f_calc, p_izq, p_val))

    # 5) Comparacion
    print("\n5) COMPARACION:")
    if p_val <= alfa: print("{:.5f} <= {:.4f} (p_value <= Alfa)".format(p_val, alfa))
    else: print("{:.5f} > {:.4f} (p_value > Alfa)".format(p_val, alfa))

    # 6) Conclusion Super Detallada
    print("\n6) CONCLUSION:")
    if p_val <= alfa:
        print("--> SE RECHAZA H0")
        if tipo_form == 1:
            print("  Las varianzas poblacionales")
            print("  son estadisticamente DIFERENTES")
        elif tipo_form == 2:
            print("  Al menos una de las medias")
            print("  grupales es DIFERENTE.")
        elif tipo_form == 3:
            print("  Modelo GLOBALMENTE SIGNIFICATIVO")
            print("  Las variables independientes (X)")
            print("  SI explican a la variable (Y).")
    else:
        print("--> NO SE RECHAZA H0")
        if tipo_form == 1:
            print("  Las varianzas poblacionales")
            print("  son estadisticamente IGUALES")
        elif tipo_form == 2:
            print("  Las medias grupales son")
            print("  estadisticamente IGUALES.")
        elif tipo_form == 3:
            print("  Modelo NO SIGNIFICATIVO.")
            print("  Las variables independientes (X)")
            print("  NO logran explicar a (Y).")

    # ==========================================
    # 7) INTERVALO DE CONFIANZA (PASO A PASO)
    # ==========================================
    print("\n==========================================")
    print("7) INTERVALO DE CONFIANZA {:.0f}%:".format((1-alfa)*100))
    print("==========================================")
    
    print("- Valores Criticos F (Asimetricos):")
    print("  1. Calcular auto (Aprox/Calculadora)")
    print("  2. Ingresar desde mi tabla (Exacto)")
    opc_ic = int(input("  Opcion: "))
    
    if opc_ic == 1:
        if v1 < 10 or v2 < 10:
            print("\n  [!] AVISO: Usando aproximacion con v<10")
        F_crit_1 = inv_f(1.0 - alfa/2.0, v1, v2)
        F_crit_2 = inv_f(1.0 - alfa/2.0, v2, v1)
        print("\n  Form: F1 = F_(alfa/2, v1, v2)")
        print("  Sust: F1 = F_({:.3f}, {:.0f}, {:.0f})".format(alfa/2.0, v1, v2))
        print("  Res : F1 = {:.4f}".format(F_crit_1))
        
        print("\n  Form: F2 = F_(alfa/2, v2, v1)")
        print("  Sust: F2 = F_({:.3f}, {:.0f}, {:.0f})".format(alfa/2.0, v2, v1))
        print("  Res : F2 = {:.4f}".format(F_crit_2))
    else:
        print("\n  >> Busca en tu tabla impresa:")
        print("  F1 = F_({:.3f}, {:.0f}, {:.0f})".format(alfa/2.0, v1, v2))
        F_crit_1 = float(input("  Ingresa valor F1: "))
        print("  F2 = F_({:.3f}, {:.0f}, {:.0f})".format(alfa/2.0, v2, v1))
        F_crit_2 = float(input("  Ingresa valor F2: "))
    
    L_inf = ratio_ic * (1.0 / F_crit_1)
    L_sup = ratio_ic * F_crit_2
    
    print("\n- Calculo del Intervalo (IC):")
    print("  Form: IC = [ (Razon) * (1/F1) , (Razon) * F2 ]")
    print("  Sust: IC = [ ({:.4f})*(1/{:.4f}) , ({:.4f})*({:.4f}) ]".format(ratio_ic, F_crit_1, ratio_ic, F_crit_2))
    print("  Res : IC = [{:.4f}, {:.4f}]".format(L_inf, L_sup))
    
    print("\n- Interpretacion IC:")
    if tipo_form == 1:
        if L_inf <= 1.0 <= L_sup:
            print("  El 1 ESTA dentro del intervalo.")
            print("  -> Las varianzas son estadisticamente IGUALES.")
        else:
            print("  El 1 NO ESTA dentro del intervalo.")
            print("  -> Las varianzas son estadisticamente DIFERENTES.")
    elif tipo_form == 2:
        print("  Este IC representa la razon de varianza")
        print("  explicada por el factor vs el error.")
    elif tipo_form == 3:
        print("  Este IC representa la razon de varianza")
        print("  explicada por el modelo de regresion (MSR/MSE).")

    print("\n\n==== FIN (SCROLL ARRIBA ^) ===")

main()