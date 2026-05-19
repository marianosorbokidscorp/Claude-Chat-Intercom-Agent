# Sistema Multi-Agente Claude + Obsidian

Sistema para coordinar múltiples chats de Claude especializados que se comunican entre sí y comparten conocimiento en un vault de Obsidian.

## Cómo arrancar

1. Instalá [Claude Code](https://claude.ai/code) si no lo tenés
2. Abrí esta carpeta en Claude Code (`File → Open Folder`)
3. Escribile cualquier cosa a Claude
4. Claude te guía por todo el resto del setup (unos 15 minutos)

## Qué vas a tener al final

- Un vault de Obsidian con estructura lista para múltiples agentes
- Un CLAUDE.md personalizado para cada chat especializado
- Un sistema de mensajería entre chats vía archivos
- Hub notes compartidas donde todos los chats contribuyen

## Estructura de este paquete

```
CLAUDE.md                  ← el guía del setup (Claude lo lee automáticamente)
templates/                 ← plantillas para todos los archivos del sistema
chat_configs/              ← aquí se generan los CLAUDE.md de cada chat (durante el setup)
```

## Requisitos

- Claude Code instalado
- Windows 10/11 (el setup también funciona en Mac/Linux con paths adaptados)
- Obsidian (el setup lo instala si no lo tenés)
