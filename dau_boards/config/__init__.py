"""The board options, as a Hydra config tree. Importable so
``pkg:dau_boards.config`` resolves on the search path (registered through
the ``hydra.lernaplugins`` entry point): installing this package is what
makes ``platform=platforms/<vendor>/<board>`` select a board."""
