# Architecture summary

Confined-by-construction MCP file server, read-only, stdio transport with no network. Roots come only from the owner configuration. Paths are always relative, canonicalized, symlink-resolved before the confinement check, and opened component by component with directory descriptors and O_NOFOLLOW against TOCTOU races. Sensitive names are refused even inside the root. Audit records verdict and hash, never content. See `docs/ARQUITETURA.md` for the full description in Portuguese.
