# LEONARDO DANIEL AVIÑA NERI
# DATE: 20/01/2026  (dd/mm/aaaa)
# MAJOR: LIDIA
# Universidad de Guanajuato - Campus Irapuato-Salamanca
# Email: ld.avinaneri@ugto.mx
# UDA: INFERENCIA Y MODELADO PROBABÍLISTA
# DESCRIPTION: 
# library(tidyverse)
# library(broom)     # convert statistical analysis objects from R into tidy tibbles

data_penguins <- data.frame(
  species = c("Adelie", "Chinstrap", "Gentoo", "Adelie", "Gentoo", "Chinstrap"),
  body_mass_g = c(3700, 3800, 5000, 3200, 4500, 3900),
  flipper_length_mm = c(181, 195, 210, 180, 215, 200)
)

model <- lm(body_mass_g ~ flipper_length_mm, data = data_penguins)

summary(model)

predict(model)
