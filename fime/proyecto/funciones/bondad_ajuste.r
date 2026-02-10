# LEONARDO DANIEL AVIÑA NERI
# DATE: 10/02/2026  (dd/mm/aaaa)
# MAJOR: LIDIA
# Universidad de Guanajuato - Campus Irapuato-Salamanca
# Email: ld.avinaneri@ugto.mx
# UDA: INFERENCIA Y MODELADO PROBABÍLISTA
# DESCRIPTION: 
# library(tidyverse)
# library(broom)     # convert statistical analysis objects from R into tidy tibbles

bondad_ajuste <- function(datos_observados, probabilidades, alpha=0.05, p=0) {
  N <- sum(datos_observados)
  Ei <- N * probabilidades

  chi2 <- sum( ((datos_observados-Ei)**2) / Ei )

  m <- length(datos_observados)
  df <- m - 1 - p

  chi_2_crit <- qchisq(1-alpha, df)

  print(paste0("chi2 calculado: ", chi2))
  print(paste0("chi2 crítico: ", chi_2_crit))


  resultado <- ifelse(chi2 < chi_2_crit, "H_0 se acepta (sí se cumple la condición)", "H_0 Se rechaza (no se cumple la condición)")

  return(
    list(
      chi2 = chi2,
      chi_2_crit = chi_2_crit,
      "chi2 < chi_2_crit" = resultado
    )
  )
}

d <- c(2, 34, 56, 7)
p <- c(0.1, 0.6, 0.15, 0.15)

bondad_ajuste(d, p)
