# .Rprofile: carga .RData al iniciar y guarda al cerrar
# Coloca este archivo en la raíz del proyecto (ej. `inferencia/.Rprofile`).

.First <- function() {
  if (file.exists(".RData")) {
    tryCatch({
      load(".RData", envir = .GlobalEnv)
    }, error = function(e) {
      message(".RData exists but failed to load: ", conditionMessage(e))
    })
  }

  # If a scripts/init.R exists, source it to load .rds objects from data/
  if (file.exists("scripts/init.R")) {
    tryCatch({
      sys.source("scripts/init.R", envir = .GlobalEnv)
    }, error = function(e) {
      message("Failed to source scripts/init.R: ", conditionMessage(e))
    })
  }
  invisible(NULL)
}

.Last <- function() {
  tryCatch({
    # If a save script exists, run it first to persist .rds objects
    if (file.exists("scripts/save_all_rds.R")) {
      tryCatch({
        sys.source("scripts/save_all_rds.R", envir = .GlobalEnv)
      }, error = function(e) {
        message("Failed to run scripts/save_all_rds.R: ", conditionMessage(e))
      })
    }

    save.image(file = ".RData")
  }, error = function(e) {
    message("Failed to save .RData: ", conditionMessage(e))
  })
  invisible(NULL)
}

# Nota:
# - .Last se ejecuta en cierres normales de la sesión (por ejemplo, al ejecutar q() o cerrar correctamente).
# - Si la sesión se mata forzosamente, .Last puede no ejecutarse; para seguridad, usa saveRDS() explícito.

# Register a shutdown finalizer that runs on R exit (more robust than .Last in some cases).
# It will attempt to run the save script and save the workspace on normal shutdown.
# This still cannot run if the process is killed with SIGKILL or the OS force-closes the IDE.
.__pos_shutdown_env <- new.env()
reg.finalizer(.__pos_shutdown_env, function(e) {
  tryCatch({
    if (file.exists("scripts/save_all_rds.R")) {
      tryCatch(sys.source("scripts/save_all_rds.R", envir = .GlobalEnv), error = function(e) {})
    }
  }, error = function(e) {})
  tryCatch(save.image(file = ".RData"), error = function(e) {})
}, onexit = TRUE)