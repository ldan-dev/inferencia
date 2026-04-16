import math

# --- FUNCIONES MATEMATICAS (Aproximaciones sin Scipy) ---
def std_norm_cdf(z):
    if z < 0: return 1.0 - std_norm_cdf(-z)
    b1, b2, b3, b4, b5 = 0.319381530, -0.356563782, 1.781477937, -1.821255978, 1.330274429
    p, c = 0.2316419, 0.39894228
    t = 1.0 / (1.0 + p * z)
    return 1.0 - c * math.exp(-z * z / 2.0) * t * (t * (t * (t * (t * b5 + b4) + b3) + b2) + b1)

def t_cdf(t_val, df):
    if df <= 0: return 0.0
    if t_val == 0: return 0.5
    def f(x): return math.pow(1.0 + (x*x)/df, -(df+1)/2.0)
    limit = math.atan(abs(t_val))
    h = limit / 100
    tot = sum((1 if i==0 or i==100 else (4 if i%2!=0 else 2)) * f(math.tan(i*h)) * (1.0 + math.tan(i*h)**2) for i in range(101))
    int_t = (h / 3.0) * tot
    h_inf = (math.pi / 2.0) / 100
    tot_inf = sum((1 if i==0 or i==100 else (4 if i%2!=0 else 2)) * (0 if i*h_inf >= math.pi/2 else f(math.tan(i*h_inf)) * (1.0 + math.tan(i*h_inf)**2)) for i in range(101))
    int_inf = (h_inf / 3.0) * tot_inf
    p_half = int_t / (2.0 * int_inf)
    return 0.5 + p_half if t_val > 0 else 0.5 - p_half

def f_cdf(f_val, v1, v2):
    if f_val <= 0: return 0.0
    z_num = (1.0 - 2.0/(9.0*v2)) * math.pow(f_val, 1.0/3.0) - (1.0 - 2.0/(9.0*v1))
    z_den = math.sqrt(2.0/(9.0*v1) + (2.0/(9.0*v2)) * math.pow(f_val, 2.0/3.0))
    return std_norm_cdf(z_num / z_den)

# --- BUSCADORES DE VALORES CRITICOS (Busqueda Binaria) ---
def inv_norm(p):
    low, high = 0.0, 10.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if std_norm_cdf(mid) < p: low = mid
        else: high = mid
    return mid

def inv_t(p, df):
    low, high = 0.0, 500.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if t_cdf(mid, df) < p: low = mid
        else: high = mid
    return mid

def inv_f(p, v1, v2):
    low, high = 0.0, 2000.0
    for _ in range(50):
        mid = (low + high) / 2.0
        if f_cdf(mid, v1, v2) < p: low = mid
        else: high = mid
    return mid

# --- PROGRAMA PRINCIPAL ---
def main():
    print("=== CALCULADORA DE I.C. ===")
    print("1. Z (Media / Proporciones)")
    print("2. t (Medias n<30)")
    print("3. F (Razon Varianzas)")
    try:
        opc_dist = int(input("Distribucion (1-3): "))
        confianza = float(input("Nivel Confianza (ej 0.95): "))
        alfa = 1.0 - confianza
    except: return

    print("\n" + "="*25)
    print(" PROCEDIMIENTO PASO A PASO")
    print("="*25)

    # ==========================================
    # INTERVALOS Z
    # ==========================================
    if opc_dist == 1:
        print("\n--- TIPO DE INTERVALO Z ---")
        print("1. Una Media")
        print("2. Una Proporcion")
        print("3. Diferencia Proporciones")
        tipo = int(input("Opcion (1-3): "))
        
        Z_crit = inv_norm(1.0 - alfa/2.0)
        print("\nVALOR CRITICO:")
        print("Z_(alfa/2) = {:.3f}".format(Z_crit))

        if tipo == 1:
            n = float(input("\nn: "))
            x_bar = float(input("x_bar (Media): "))
            sigma = float(input("sigma (Desv Poblac): "))
            
            E = Z_crit * (sigma / math.sqrt(n))
            print("\nMARGEN DE ERROR (E):")
            print("E = Z * (sigma / sqrt(n))")
            print("E = {:.3f} * ({:.4f} / sqrt({:.0f}))".format(Z_crit, sigma, n))
            print("E = {:.4f}".format(E))
            
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [x_bar - E, x_bar + E]")
            print("IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))
            
        elif tipo == 2:
            n = float(input("\nn (total): "))
            x = float(input("x (exitos): "))
            p_hat = x / n
            print("p_hat = {:.4f}".format(p_hat))
            
            E = Z_crit * math.sqrt((p_hat * (1 - p_hat)) / n)
            print("\nMARGEN DE ERROR (E):")
            print("E = Z * sqrt( p_hat(1-p_hat) / n )")
            print("E = {:.3f} * sqrt( {:.4f}({:.4f}) / {:.0f} )".format(Z_crit, p_hat, 1-p_hat, n))
            print("E = {:.4f}".format(E))
            
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [p_hat - E, p_hat + E]")
            print("IC = [{:.4f}, {:.4f}]".format(p_hat - E, p_hat + E))
            
        elif tipo == 3:
            n1 = float(input("\nn1: "))
            x1 = float(input("x1: "))
            n2 = float(input("n2: "))
            x2 = float(input("x2: "))
            p1 = x1 / n1
            p2 = x2 / n2
            diff = p1 - p2
            print("p1 = {:.4f}, p2 = {:.4f}".format(p1, p2))
            
            E = Z_crit * math.sqrt((p1*(1-p1)/n1) + (p2*(1-p2)/n2))
            print("\nMARGEN DE ERROR (E):")
            print("E = Z * sqrt( p1(1-p1)/n1 + p2(1-p2)/n2 )")
            print("E = {:.4f}".format(E))
            
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [(p1-p2) - E, (p1-p2) + E]")
            print("IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
            if (diff - E) <= 0 <= (diff + E):
                print("El 0 esta en el IC (Props IGUALES)")

    # ==========================================
    # INTERVALOS t-STUDENT
    # ==========================================
    elif opc_dist == 2:
        print("\n--- TIPO DE INTERVALO t ---")
        print("1. Una Media")
        print("2. Dos Medias (Var. Iguales)")
        print("3. Emparejadas (Antes/Desp)")
        tipo = int(input("Opcion (1-3): "))
        
        if tipo == 1:
            n = float(input("\nn: "))
            x_bar = float(input("x_bar: "))
            s = float(input("s (Desv Muestral): "))
            df = n - 1
            t_crit = inv_t(1.0 - alfa/2.0, df)
            
            print("\nVALOR CRITICO:")
            print("df = n - 1 = {:.0f}".format(df))
            print("t_(alfa/2, df) = {:.3f}".format(t_crit))
            
            E = t_crit * (s / math.sqrt(n))
            print("\nMARGEN DE ERROR (E):")
            print("E = t * (s / sqrt(n)) = {:.4f}".format(E))
            
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [x_bar - E, x_bar + E]")
            print("IC = [{:.4f}, {:.4f}]".format(x_bar - E, x_bar + E))
            
        elif tipo == 2:
            n1 = float(input("\nn1: "))
            x_bar1 = float(input("x_bar1: "))
            s1 = float(input("s1: "))
            n2 = float(input("n2: "))
            x_bar2 = float(input("x_bar2: "))
            s2 = float(input("s2: "))
            
            df = n1 + n2 - 2
            t_crit = inv_t(1.0 - alfa/2.0, df)
            
            print("\nVALOR CRITICO:")
            print("df = n1 + n2 - 2 = {:.0f}".format(df))
            print("t_(alfa/2, df) = {:.3f}".format(t_crit))
            
            var1, var2 = s1**2, s2**2
            Sp = math.sqrt(((n1-1)*var1 + (n2-1)*var2) / df)
            print("\nDESV COMBINADA (Sp):")
            print("Sp = {:.4f}".format(Sp))
            
            E = t_crit * Sp * math.sqrt((1/n1) + (1/n2))
            print("\nMARGEN DE ERROR (E):")
            print("E = t * Sp * sqrt(1/n1 + 1/n2) = {:.4f}".format(E))
            
            diff = x_bar1 - x_bar2
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [(x1-x2) - E, (x1-x2) + E]")
            print("IC = [{:.4f}, {:.4f}]".format(diff - E, diff + E))
            
        elif tipo == 3:
            n = float(input("\nn (pares): "))
            d_bar = float(input("d_bar (Media difs): "))
            s_d = float(input("s_d (Desv difs): "))
            df = n - 1
            t_crit = inv_t(1.0 - alfa/2.0, df)
            
            print("\nVALOR CRITICO:")
            print("df = n - 1 = {:.0f}".format(df))
            print("t_(alfa/2, df) = {:.3f}".format(t_crit))
            
            E = t_crit * (s_d / math.sqrt(n))
            print("\nMARGEN DE ERROR (E):")
            print("E = t * (s_d / sqrt(n)) = {:.4f}".format(E))
            
            print("\nINTERVALO DE CONFIANZA:")
            print("IC = [d_bar - E, d_bar + E]")
            print("IC = [{:.4f}, {:.4f}]".format(d_bar - E, d_bar + E))

    # ==========================================
    # INTERVALOS F (RAZON DE VARIANZAS)
    # ==========================================
    elif opc_dist == 3:
        print("\n--- RAZON DE VARIANZAS ---")
        n1 = float(input("n1 (Var Mayor): "))
        var1 = float(input("Var 1 (s1^2): "))
        n2 = float(input("n2 (Var Menor): "))
        var2 = float(input("Var 2 (s2^2): "))
        
        v1, v2 = n1 - 1, n2 - 1
        print("\nGRADOS DE LIBERTAD:")
        print("v1 (Num) = n1 - 1 = {:.0f}".format(v1))
        print("v2 (Den) = n2 - 1 = {:.0f}".format(v2))
        
        # Para F, se ocupan ambos valores críticos invertidos
        F_crit_1 = inv_f(1.0 - alfa/2.0, v1, v2)
        F_crit_2 = inv_f(1.0 - alfa/2.0, v2, v1)
        
        print("\nVALORES CRITICOS:")
        print("F_(alfa/2, v1, v2) = {:.3f}".format(F_crit_1))
        print("F_(alfa/2, v2, v1) = {:.3f}".format(F_crit_2))
        
        ratio = var1 / var2
        print("\nRAZON PUNTUAL:")
        print("s1^2 / s2^2 = {:.4f} / {:.4f} = {:.4f}".format(var1, var2, ratio))
        
        L_inf = ratio * (1.0 / F_crit_1)
        L_sup = ratio * F_crit_2
        
        print("\nINTERVALO DE CONFIANZA:")
        print("IC = [(s1^2/s2^2)*(1/F1), (s1^2/s2^2)*F2]")
        print("IC = [{:.4f}, {:.4f}]".format(L_inf, L_sup))
        
        if L_inf <= 1.0 <= L_sup:
            print("\nEl 1 esta en el intervalo.")
            print("-> Varianzas posibles IGUALES.")
        else:
            print("\nEl 1 NO esta en el intervalo.")
            print("-> Varianzas DIFERENTES.")

    print("\n=== FIN (SCROLL ARRIBA ^) ===")

main()