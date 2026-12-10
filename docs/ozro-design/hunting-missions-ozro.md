# Hunting Missions OzRo (WIP)

Script: `npc/custom/ozro/hunting_rastreadores.txt`

## Lore (A+B)

**Liora** — cazadora privada de plagas/alimañas por contrato. Paga porque le conviene, no por el reino.  
Tras una **rencilla** con gremio/oficiales trabaja **fuera del radar**.  
**Othman** — socio: tratos, trofeos (gacha) y el que la convence cuando alguien vale.

## Gate (cuenta)

| Paso | Qué |
| --- | --- |
| 1 | Liora te echa: *búscame mañana* (aprende que viajan). `#ozro_hunt_day` |
| 2 | Otro día: aún no confía → habla con Othman |
| 3 | Othman cuenta la rencilla / el negocio → vuelve a convencerla |
| 4 | Intentas convencer a Liora → te manda a la prueba de Othman |
| 5 | Othman asigna **encargo aleatorio** del pool mid |
| 6 | Entregas → Othman habla con ella → `#ozro_hunt_ok` → contratos |

## Pool de encargo (elige 1 al azar)

Pool mid (cantidad según rareza). **Autor:** saber de dónde sale cada ítem; **no** recitar farm spots ni rareza en el diálogo de Othman.

| ID | Qty | Item (pista) |
| --: | --: | --- |
| 930 | 18 | Rotten Bandage (Mummy) |
| 926 | 15 | Snake Scale (Side Winder) |
| 954 | 12 | Shining Scale |
| 937 | 12 | Venom Canine |
| 943 | 15 | Solid Shell (Mantis) |
| 934 | 12 | Memento (Mummy) |
| 928 | 15 | Insect Feeler (Dustiness) |
| 1058 | 12 | Moth Wings |
| 941 | 12 | Nose Ring (Minorous) |
| 953 | 12 | Stone Heart (Horong) |
| 1043 | 15 | Orc Claw |
| 1044 | 12 | Zenorc's Fang |
| 1012 | 12 | Frill (Driller) |
| 958 | 10 | Horrendous Mouth (Requiem) |
| 7002 | 8 | Ogre Tooth (High Orc) |
| 1022 | 5 | Nine Tails |
| 7110 | 10 | Broken Sword (Pasana) |
| 7153 | 8 | Worn-out Kimono (Miyabi) |

## Tras el gate

- Contratos mid (sin banda Poring): zeny + **1 plata**
- Othman gacha tiers **1/2/3/5/8/10** platas
- Rotación 7 ciudades Dom–Sáb
