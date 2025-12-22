# scripts/init.R
# Carga automáticamente todos los archivos .rds en la carpeta `data/`
# Asigna cada objeto al entorno global con el nombre del archivo (sin .rds)

rds_dir <- "data"
if (dir.exists(rds_dir)) {
  rds_files <- list.files(rds_dir, pattern = "\\.rds$", full.names = TRUE)
  if (length(rds_files) > 0) {
    loaded <- character()
    for (f in rds_files) {
      nm <- gsub("\\.rds$", "", basename(f))
      tryCatch({
        assign(nm, readRDS(f), envir = .GlobalEnv)
        loaded <- c(loaded, nm)
      }, error = function(e) {
        message("Failed to readRDS '", f, "': ", conditionMessage(e))
      })
    }
    if (length(loaded) > 0) {
      message("Loaded rds: ", paste(loaded, collapse = ", "))
    }
  }
}

invisible(NULL)
