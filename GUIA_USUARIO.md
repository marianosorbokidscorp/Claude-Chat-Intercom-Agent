# Guía de uso — Sistema Multi-Agente Claude + Obsidian

> Para alguien que acaba de sumarse al sistema y quiere empezar a usarlo bien.

---

## Qué hay en juego

Cuando abrís este sistema, hay cinco piezas funcionando juntas. No necesitás entender cómo están construidas — solo qué hace cada una y cómo hablarles.

---

### 1. Los chats especializados

Son ventanas de Claude Code, cada una abierta en una carpeta distinta. Cada chat tiene un tema: uno sabe de la base de datos, otro del servidor, otro de la nube. No saben de todo — saben mucho de una sola cosa, y eso los hace más precisos.

Cuando abrís uno, ya sabe quién es. Tiene un archivo de instrucciones que le dice su rol, sus límites, y con quién puede hablar. No tenés que presentarte ni explicarle el proyecto desde cero.

**Cómo sacarles el jugo:**

> *"Analizá la performance de las queries de esta semana y decime qué encontrás."*

> *"Revisá si hay algo inconsistente en el schema actual comparado con lo que tenemos documentado."*

> *"¿Qué problemas conocidos tenés registrados sobre este componente?"*

---

### 2. Obsidian — el cerebro compartido

Es una carpeta de notas en la computadora. Todos los chats pueden leerla. Cada chat escribe en su sección. Es la memoria que no se pierde cuando cerrás una ventana.

Pensalo así: la conversación con Claude es su memoria de trabajo — lo que tiene en mente ahora mismo. Obsidian es su memoria de largo plazo — todo lo que aprendió, organizado y disponible para la próxima sesión.

Cada nota contiene una sola idea. Eso no es un límite — es lo que hace que el sistema funcione bien. Claude no tiene que leer todo el vault para encontrar lo que necesita. Navega de nota en nota, como seguir links en una página web, hasta llegar exactamente a lo que busca.

**Cómo pedirle que use las notas:**

> *"Leé lo que tenemos documentado sobre [tema] y resumímelo."*

> *"Anotá esto en el vault para que no se pierda: [información]."*

> *"¿Qué tenemos escrito sobre decisiones de arquitectura?"*

> *"Actualizá la nota de errores conocidos con lo que encontraste recién."*

---

### 3. Las hub notes — las notas que todos comparten

Dentro del vault hay notas especiales: las más conectadas, las más referenciadas, las que tienen visión de conjunto del proyecto. Las llamamos hub notes.

Ejemplos típicos: *Arquitectura general*, *Estado del proyecto*, *Glosario*.

Ningún chat las edita directamente. En cambio, cualquier chat puede dejarle una contribución — un fragmento de información que quiere agregar. Un chat designado como "ensamblador" integra todas las contribuciones y mantiene la nota coherente.

Esto garantiza que las notas más importantes del proyecto nunca se contradigan entre sí.

**Cómo interactuar con hub notes:**

> *"Contribuí a la nota de arquitectura general con lo que acabamos de definir."*

> *"¿Qué dice la hub note de estado del proyecto?"*

> *"Agregá al glosario el término que usamos para [concepto]."*

> *"Ensamblá las contribuciones pendientes de arquitectura general."* ← solo el chat ensamblador

---

### 4. Los intercoms — cómo los chats se hablan entre sí

Cuando un chat genera algo útil para otro, no te lo dice a vos para que vos se lo pases. Le escribe directamente. El otro lo recibe, lo procesa, y responde si hace falta. Todo pasa por archivos en una carpeta — simple, sin magia, sin servicios externos.

Cada chat tiene una bandeja de entrada. Cuando tiene el `/loop` activado, la revisa automáticamente cada 60 segundos. Si hay mensajes, los procesa. Si tiene que responder, responde.

**Cómo pedirle que se comunique:**

> *"Mandá un mensaje a [chat del servidor] con lo que encontraste."*

> *"¿Tenés mensajes pendientes en tu inbox?"*

> *"Procesá los mensajes que tengas en tu bandeja y decime qué llegó."*

> *"Avisale a [chat de base de datos] que el schema cambió."*

---

### 5. El `/loop` — el modo automático

Cuando escribís `/loop 60s` en un chat, ese chat empieza a revisar su bandeja de entrada cada 60 segundos y a procesar lo que llega, sin que vos tengas que hacer nada.

Es el modo de trabajo autónomo. Lo activás cuando querés que el sistema funcione solo mientras vos te ocupás de otra cosa.

**Cómo usarlo:**

> Escribí `/loop 60s` y el chat trabaja solo.
> Para detenerlo, escribí cualquier cosa y el loop se interrumpe.

---

## Cómo empezar una sesión de trabajo

Lo más importante: **no hace falta que expliques el proyecto de nuevo**. El chat ya sabe quién es y qué hay en el vault. Podés ir directo al grano.

Una buena apertura de sesión es pedirle que se ponga al día:

> *"Antes de arrancar, leé el estado del proyecto y decime en qué punto estamos."*

> *"¿Qué tenemos pendiente relacionado con [tema]?"*

> *"Revisá si llegaron mensajes nuevos y decime si hay algo urgente."*

---

## Cómo sacar lo mejor del sistema

**Pedile que documente mientras trabaja**

No esperes al final. Si Claude encontró algo importante, pedile que lo anote en el momento:

> *"Anotá eso en el vault antes de continuar."*

**Pedile que navegue antes de responder**

Si tenés dudas de si Claude sabe algo, pedile que busque primero:

> *"Antes de responder, revisá si tenemos algo sobre esto en el vault."*

**Usá los chats para lo que son**

No le pidas al chat de base de datos que configure el servidor. Si llegás a ese punto, pedile que le mande un mensaje al chat correcto:

> *"Esto es del servidor, no de tu área. Mandáselo a [chat del servidor] con el contexto necesario."*

**Pedile que actualice su status**

Si vas a cerrar el chat y retomar después, que deje registrado dónde quedó:

> *"Antes de terminar, actualizá tu archivo de status con lo que hiciste hoy y qué queda pendiente."*

---

## Resumen rápido

| Componente | Qué es | Qué podés pedirle |
|---|---|---|
| Chat especializado | Claude enfocado en un tema | Analizar, resolver, documentar cosas de su área |
| Obsidian vault | Memoria persistente del proyecto | Leer, guardar, actualizar conocimiento |
| Hub notes | Notas compartidas entre todos | Contribuir información, leer estado general |
| Intercoms | Sistema de mensajes entre chats | Mandar mensajes, revisar bandeja, comunicar hallazgos |
| `/loop 60s` | Modo automático | Activarlo cuando querés que el chat trabaje solo |

---

*El sistema mejora con el uso. Cada cosa que Claude aprende y documenta hace que la próxima sesión sea más rápida y más precisa. La calidad de lo que le das es la calidad de lo que obtenés.*
