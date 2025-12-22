# scripts/save_all_rds.R
# Guarda automáticamente objetos (no-función) del entorno global como .rds en `data/`.
# Ajusta `autosave_include` y `autosave_exclude` según necesidad.

rds_dir <- "data"
dir.create(rds_dir, showWarnings = FALSE, recursive = TRUE)

# Si quieres limitar qué objetos guardar, pon sus nombres en `autosave_include`.
# NULL = guardar todos (salvo exclusiones).
autosave_include <- NULL

# Nombres a excluir siempre (puedes añadir más)
autosave_exclude <- c(".First", ".Last")

objs <- ls(envir = .GlobalEnv, all.names = FALSE)
if (!is.null(autosave_include)) objs <- intersect(objs, autosave_include)
if (length(autosave_exclude) > 0) objs <- setdiff(objs, autosave_exclude)

saved <- character()
for (nm in objs) {
  tryCatch({
    obj <- get(nm, envir = .GlobalEnv)
    if (is.function(obj)) next
    fname <- file.path(rds_dir, paste0(nm, ".rds"))
    saveRDS(obj, fname)
    saved <- c(saved, nm)
  }, error = function(e) {
    message("Failed to save '", nm, "': ", conditionMessage(e))
  })
}

if (length(saved) > 0) message("Saved rds: ", paste(saved, collapse = ", "))

invisible(NULL)
