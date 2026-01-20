# LEONARDO DANIEL AVIÑA NERI
# DATE: 19/12/2025  (dd/mm/aaaa)
# MAJOR: LIDIA
# Universidad de Guanajuato - Campus Irapuato-Salamanca
# Email: ld.avinaneri@ugto.mx
# UDA: INFERENCIA Y MODELADO PROBABÍLISTA
# DESCRIPTION: 
library(tidyverse)
# library(broom)     # convert statistical analysis objects from R into tidy tibbles

# quantiles
quantile(iris$Sepal.Width, probs = c(0.25, 0.5, 0.75))
quantile(iris$Sepal.Width, probs = seq(0, 1, 0.25))

# IDENTIFY OUTLIERS:
# iris < Q1 - 1.5 * IQR
# iris > Q3 + 1.5 * IQR
# note: sometimes is 2 instead of 1.5
# IQR <- quantile(iris$Sepal.Width, 0.75) - quantile(iris$Sepal.Width, 0.25)
IQR <- IQR(iris$Sepal.Width)
lower_bound <- quantile(iris$Sepal.Width, 0.25) - 1.5 * IQR
upper_bound <- quantile(iris$Sepal.Width, 0.75) + 1.5 * IQR
outliers <-
iris |> filter(iris$Sepal.Width < lower_bound | iris$Sepal.Width > upper_bound)
outliers

outliers %>%
  ggplot(aes(x = Sepal.Width)) +
  geom_histogram(bins = 11) +
  labs(title = "Outliers in Sepal Width")


# ----- PLOTTING USING VISUALIZATION GRAMMAR ----
# 1. DATA
# 2. AESTHETICS: variables to be plotted aes(x=, y=, color=, fill=)
# 3. GEOMETRY: type of plot geom_point(), geom_jitter(), geom_line(), geom_bar(), etc.
# 4. FACETS: subplots facet_wrap(), facet_grid(), etc.
# 5. STATISTICS: statistical transformations stat_smooth(), stat_summary(), etc.
# 6. COORDINATES: coordinate system coord_cartesian(), coord_flip(), etc.
# 7. THEMES: overall appearance theme_minimal(), theme_classic(), etc.

# 1. DATA, 2. AESTHETICS, 3. GEOMETRY
p <- iris |> 
  ggplot(aes(x = Sepal.Length, y = Sepal.Width, color = Species)) +
  geom_jitter(size = 3, alpha = 0.7) 

p

# 4. FACETS
p <- p +
  facet_grid(. ~ Species) # .~ Var: rows ~ columns: it means "for each level of Species, create a separate column". ; Var ~ .: columns ~ rows: it means "for each level of Var, create a separate row".

p

# 5. STATISTICS:
p <- p +
  stat_smooth(method = "lm", se = FALSE, color = "red") # add linear regression line without confidence interval 

p

# 6. COORDINATES:
p <- p +
  coord_equal()
p

# 7. THEMES:
p <- p +
  theme_minimal()

p

# labs:
p <- p +
  labs(title = "Sepal Length vs Sepal Width",
       subtitle = "Iris Dataset",
       x = "Sepal Length (cm)",
       y = "Sepal Width (cm)",
       color = "Species")

p

# center title
p <- p +
  theme(plot.title = element_text(hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5))

p

# change legend title and labels
p <- p + scale_color_discrete("title", labels=c("t1","t2","t3") )
p

# save plot
ggsave("sepallength_sepalwidth_iris.png", plot = p, width = 8, height = 6)

