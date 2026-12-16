# Local patches to PaperMod v8.0 (2026-12-16)

Hugo 0.146 rewrote the template engine; three lines in v8.0 no longer resolve. Nothing visual was changed.

1. `layouts/partials/templates/{opengraph,twitter_cards,schema_json}.html`
   `partial "partials/templates/_funcs/get-page-images"` → `partial "templates/_funcs/get-page-images"`
   (Hugo 0.172: "superfluous prefix", the prefixed name is not found).
2. `layouts/partials/templates/opengraph.html` and `twitter_cards.html`
   removed the `else {{ with site.Social… }}` fallback: `.Site.Social` was removed from Hugo
   (0.124 deprecated, later removed) and errors at build time.

Re-apply these after any theme upgrade, or move to a PaperMod release that supports current Hugo.
