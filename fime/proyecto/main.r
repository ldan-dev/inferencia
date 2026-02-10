# LEONARDO DANIEL AVIÑA NERI
# DATE: 10/02/2026  (dd/mm/aaaa)
# MAJOR: LIDIA
# Universidad de Guanajuato - Campus Irapuato-Salamanca
# Email: ld.avinaneri@ugto.mx
# UDA: INFERENCIA Y MODELADO PROBABÍLISTA
# DESCRIPTION: 
# library(tidyverse)
# library(broom)     # convert statistical analysis objects from R into tidy tibbles

library(here)
# install.packages('here')

here("funciones", "bondad_ajuste.r")
# source(here("funciones", "bondad_ajuste.r"))

categorias <- 0:5
observados <- c(30, 75, 60, 25, 8, 2)

n <- 5
p <- 0.3
probabilidades <- dbinom(categorias, n, p)

bondad_ajuste(observados, probabilidades)


# obtener limites:
lim_inf <- categorias[ 1: length(categorias) - 1 ]
lim_sup <- categorias[ 2: length(categorias) ]

mar_clase <- (lim_inf + lim_sup) / 2
