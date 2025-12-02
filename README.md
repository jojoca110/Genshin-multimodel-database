# Genshin Impact Multi-Model Database System

A comprehensive database project exploring three different data management paradigms (Relational, XML, and NoSQL) applied to the game Genshin Impact. This project demonstrates the design, implementation, and analysis of data structures for managing player inventories, characters, weapons, artifacts, and combat statistics.

**Course:** Gestión de Datos en Medios Digitales
**Institution:** Universidad Rey Juan Carlos
**Program:** Grado en Diseño y Desarrollo de Videojuegos 2024/2025
**Author:** Joaquín Joya Cacín

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Part 1: Relational Database (SQLite)](#part-1-relational-database-sqlite)
- [Part 2: XML Data Management](#part-2-xml-data-management)
- [Part 3: NoSQL Database (MongoDB)](#part-3-nosql-database-mongodb)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Key Features](#key-features)
- [Getting Started](#getting-started)
- [Database Schema Evolution](#database-schema-evolution)
- [License](#license)

---

## 🎮 Project Overview

This project models a comprehensive data management system for **Genshin Impact**, an open-world RPG that features:
- **Character collection and progression** with unique abilities and elemental affinities
- **Weapon system** with compatibility requirements and enhancement mechanics
- **Artifact system** organized in sets providing strategic bonuses
- **Team formations** for optimizing combat effectiveness
- **Combat tracking** and reward analysis for efficient resource farming

The project explores how the same domain can be modeled using three different database paradigms, each with its own advantages and trade-offs.

---

## 🗃️ Part 1: Relational Database (SQLite)

### Overview
Implements a normalized relational database design focusing on data integrity, efficient querying, and referential constraints.

### Key Components

#### Entity-Relationship Model
- **Main Entities:** JUGADOR, PERSONAJE, ARMA, ARTEFACTO, SET_ARTEFACTO, EQUIPO
- **Relationship Entities:** JUGADOR_PERSONAJE, JUGADOR_ARMA, JUGADOR_ARTEFACTO
- **Special Features:** HISTORIAL_MODIFICACIONES for audit tracking

#### Database Features
- ✅ **Normalized schema** (3NF) preventing data redundancy
- ✅ **Referential integrity** with foreign key constraints
- ✅ **Automated triggers** for equipment management and validation
- ✅ **Complex views** joining multiple tables for character builds
- ✅ **Advanced SQL queries** including:
  - Simple filters and conditions
  - Multi-table JOINs and LEFT JOINs
  - GROUP BY aggregations
  - Window functions for rankings
  - Common Table Expressions (CTEs)

#### Files
- `create_tables.sql` - Complete database schema
- `sample_insert_data.sql` - Sample game data
- `sample_queries.sql` - Demonstration queries
- `sample_updates.sql` - Update operations
- `triggers.sql` - Automated database triggers
- `GenshinDB.db` - SQLite database file
- `DiseñoDB.png` - ER diagram

### Notable Queries
- Character inventory with full equipment details
- Elemental distribution analysis per player
- Weapon arsenal statistics by rarity
- Character ranking by investment level

---

## 📄 Part 2: XML Data Management

### Overview
Transforms the relational model into XML documents with hierarchical structures, demonstrating semi-structured data management with validation schemas and querying capabilities.

### Key Components

#### XML Documents
Eight interconnected XML documents representing:
- **jugadores.xml** - Player profiles
- **personajes.xml** - Base character data
- **armas.xml** - Weapon catalog (5-star weapons)
- **sets_artefactos.xml** - Artifact set definitions
- **inventario_personajes.xml** - Player characters with equipment
- **inventario_armas.xml** - Player weapon inventories
- **inventario_artefactos.xml** - Player artifact collections
- **combates.xml** - Combat history and rewards

#### Validation Schemas
- **DTD Schemas:** For combates, inventario_armas, inventario_artefactos, jugadores
- **XSD Schemas:** For personajes, inventario_personajes, armas, sets_artefactos
  - Type restrictions (elements, weapon types, artifact types)
  - Value constraints (rarity ranges, levels)
  - Complex nested structures

#### XQuery Operations (FLOWR)
- **Filtering:** Pyro characters with 5-star rarity
- **Ordering:** Characters sorted by level
- **Aggregation:** Combat statistics per player
- **Multi-document queries:**
  - Element effectiveness by domain
  - Artifact quality analysis
  - Best-equipped character rankings

#### Automated Generation
Python scripts for generating XML data from structured datasets:
- `Jugadores.py`, `Personajes.py`, `Armas.py`
- `Inventario_personajes.py`, `Inventario_armas.py`, `Inventario_artefactos.py`
- `Combates.py`

### Advantages Over Relational Model
- Natural representation of hierarchical relationships
- Flexible handling of variable-length arrays (artifact stats)
- Self-documenting structure with embedded metadata
- Easy extensibility without schema migrations

---

## 🍃 Part 3: NoSQL Database (MongoDB)

### Overview
Implements a document-oriented database optimized for query patterns and performance, following MongoDB best practices and design patterns.

### Collection Architecture

#### 1. **players** Collection
Stores basic player information using the **Extended Reference Pattern**:
```javascript
{
  uid, username, level, world_level,
  resources: { mora, primogems, resin },
  registration_date, last_login,
  characters_count, weapons_count, artifacts_count
}
```

#### 2. **player_characters** Collection
Implements the **Embedded Documents Pattern** for complete character builds:
```javascript
{
  player_id, character_id, name, element, rarity, level,
  friendship, constellations,
  talents: { normal, elemental, burst },
  weapon: { equipped weapon details },
  artifacts: { flor, pluma, reloj, caliz, corona },
  stats: { HP, ATK, DEF, CRIT Rate, CRIT DMG, ... },
  last_updated
}
```

#### 3. **player_inventories** Collection
Arrays of weapons and artifacts using **Embedded Documents Pattern**:
```javascript
{
  player_id,
  weapons: [{ weapon details }],
  artifacts: [{ artifact with substats }]
}
```

#### 4. **combats** Collection
Combat records with team composition and rewards:
```javascript
{
  player_id, date, domain, type,
  team: [{ character_id, name, element, level }],
  duration, result, resin_spent,
  rewards: { artifacts, mora }
}
```

#### 5. **player_stats** Collection
Pre-computed statistics using the **Computed Pattern**:
```javascript
{
  player_id, username,
  total_combats, victories, defeats,
  total_resin_used, total_duration, avg_duration,
  domain_preferences, character_usage,
  resources_earned: { artifacts, mora, artifacts_by_set }
}
```

#### 6. **game_data** Collection
Reference data using the **Polymorphic Pattern**:
```javascript
{
  type: "character" | "weapon" | "artifact_set",
  id, name, element/weapon_type,
  stats, skills, recommended_builds
}
```

### Query Optimization

#### Implemented Indexes
| Collection | Index | Purpose | Performance Gain |
|-----------|-------|---------|------------------|
| `game_data` | `{ element: 1, type: 1 }` | Filter by element & type | 91.44% fewer docs examined |
| `player_characters` | `{ level: 1, constellations: 1 }` | High-level characters | 95.24% fewer docs examined |
| `players` | `{ level: -1, world_level: -1 }` | Player rankings | N/A (small dataset) |
| `combats` | `{ domain: 1, result: 1 }` | Domain analysis | 38.46% faster execution |
| `player_inventories` | `{ player_id: 1, weapons.type: 1 }` | Weapon type queries | 25% faster execution |
| `player_stats` | `{ player_id: 1, total_combats: -1 }` | Active player ranking | 14.29% faster execution |

### Advanced Aggregation Queries

1. **Most Used Characters by Element**
```javascript
db.combats.aggregate([
  { $unwind: "$team" },
  { $group: {
      _id: { element: "$team.element", character: "$team.name" },
      usage_count: { $sum: 1 },
      avg_level: { $avg: "$team.level" }
  }},
  { $sort: { "_id.element": 1, "usage_count": -1 }}
])
```

2. **Domain Efficiency Analysis**
```javascript
db.combats.aggregate([
  { $match: { "result": "Victoria" }},
  { $group: {
      _id: "$domain",
      combats: { $sum: 1 },
      avg_duration: { $avg: "$duration" },
      artifacts_per_resin: { $divide: [artifact_count, resin_spent] }
  }}
])
```

3. **Best Equipped Characters**
```javascript
db.player_characters.aggregate([
  { $addFields: {
      equipment_score: {
        $add: [
          { $multiply: ["$level", 10] },
          { $multiply: ["$rarity", 50] },
          { $multiply: ["$constellations", 30] },
          // ... more scoring logic
        ]
      }
  }},
  { $sort: { equipment_score: -1 }}
])
```

### Data Migration
Python script `xml_to_mongodb.py` converts XML documents to MongoDB collections:
- Parses XML using `xml.etree.ElementTree`
- Transforms relational structure to document-oriented format
- Generates proper ObjectIDs and nested structures
- Outputs JSON files ready for `mongoimport`

### Design Patterns Applied
- ✅ **Extended Reference Pattern** - Players collection with summary counts
- ✅ **Embedded Documents Pattern** - Complete character builds, combat records
- ✅ **Computed Pattern** - Pre-calculated player statistics
- ✅ **Polymorphic Pattern** - Unified game_data collection

---

## 📁 Project Structure

```
Genshin-multimodel-database/
│
├── Part1_SQLite_Relational/
│   ├── GenshinDB.db                    # SQLite database file
│   ├── DiseñoDB.png                    # Entity-Relationship diagram
│   ├── create_tables.sql               # Schema definition
│   ├── sample_insert_data.sql          # Sample data
│   ├── sample_queries.sql              # Query examples
│   ├── sample_updates.sql              # Update operations
│   ├── triggers.sql                    # Database triggers
│   └── Memoria_parte_1.pdf             # Complete documentation (Spanish)
│
├── Part2_XML_DTD_XSD_XQuery/
│   ├── XML/
│   │   ├── jugadores.xml
│   │   ├── personajes.xml
│   │   ├── armas.xml
│   │   ├── sets_artefactos.xml
│   │   ├── inventario_personajes.xml
│   │   ├── inventario_armas.xml
│   │   ├── inventario_artefactos.xml
│   │   └── combates.xml
│   ├── DTD_XSD/
│   │   ├── *.dtd                       # DTD validation schemas
│   │   └── *.xsd                       # XSD validation schemas
│   ├── XQuery_FLOWR/
│   │   └── *.xquery                    # XQuery examples
│   ├── Python_Scripts/
│   │   └── *.py                        # XML generation scripts
│   └── Memoria_parte_2.pdf             # Complete documentation (Spanish)
│
├── Part3_MongoDB/
│   ├── mongodb_data/
│   │   ├── players.json
│   │   ├── player_characters.json
│   │   ├── player_inventories.json
│   │   ├── combats.json
│   │   ├── player_stats.json
│   │   └── game_data.json
│   ├── index_instructions/             # Index creation commands
│   ├── xml_to_mongodb.py               # Migration script
│   ├── Operaciones_CRUD.txt            # MongoDB query examples
│   └── Memoria_Parte_3.pdf             # Complete documentation (Spanish)
│
├── LICENSE
└── README.md
```

---

## 🛠️ Technologies Used

- **SQLite 3** - Relational database engine
- **XML** - Semi-structured data representation
- **DTD & XSD** - Schema validation languages
- **XQuery** - XML query language with FLOWR expressions
- **MongoDB 6+** - Document-oriented NoSQL database
- **Python 3.8+** - Data generation and transformation scripts
  - `xml.etree.ElementTree` - XML parsing
  - `sqlite3` - Database connectivity
  - `pymongo` - MongoDB driver
- **BaseX** - XQuery processor
- **DB Browser for SQLite** - Database visualization
- **MongoDB Compass** - NoSQL database GUI

---

## ✨ Key Features

### Cross-Paradigm Data Modeling
- Same domain modeled in three different paradigms
- Comparative analysis of strengths and weaknesses
- Migration strategies between models

### Comprehensive Game Systems
- **Character Management:** Levels, talents, constellations, friendship
- **Equipment System:** Weapons and artifacts with stat calculation
- **Team Building:** 4-character formations for strategic combat
- **Resource Tracking:** Mora, primogems, resin management
- **Combat Analysis:** Domain farming efficiency and elemental effectiveness

### Advanced Query Capabilities
- **SQL:** Complex JOINs, window functions, CTEs
- **XQuery:** FLOWR expressions, multi-document queries
- **MongoDB:** Aggregation pipeline, geospatial-ready structure

### Performance Optimization
- Database triggers for automated validation
- Strategic indexes for common query patterns
- Pre-computed statistics for analytics
- Query execution plan analysis

### Data Integrity
- Referential integrity in relational model
- Schema validation in XML (DTD/XSD)
- Application-level validation in MongoDB
- Audit trail with modification history

---

## 🚀 Getting Started

### Prerequisites
```bash
# SQLite (usually pre-installed)
sqlite3 --version

# Python 3.8+
python --version

# MongoDB 6+
mongod --version

# BaseX (for XQuery)
# Download from https://basex.org/
```

### Part 1: SQLite Database

```bash
cd Part1_SQLite_Relational

# Create and populate database
sqlite3 GenshinDB.db < create_tables.sql
sqlite3 GenshinDB.db < sample_insert_data.sql
sqlite3 GenshinDB.db < triggers.sql

# Run sample queries
sqlite3 GenshinDB.db < sample_queries.sql

# Interactive mode
sqlite3 GenshinDB.db
```

### Part 2: XML Data

```bash
cd Part2_XML_DTD_XSD_XQuery

# Validate XML against DTD
xmllint --dtdvalid DTD_XSD/jugadores.dtd XML/jugadores.xml --noout

# Validate XML against XSD
xmllint --schema DTD_XSD/Personajes.xsd XML/personajes.xml --noout

# Run XQuery with BaseX
basex -i XML/personajes.xml XQuery_FLOWR/filtrado_personajes.xquery
```

### Part 3: MongoDB

```bash
cd Part3_MongoDB

# Start MongoDB service
sudo systemctl start mongod

# Import data
mongoimport --db genshin --collection players --file mongodb_data/players.json --jsonArray
mongoimport --db genshin --collection player_characters --file mongodb_data/player_characters.json --jsonArray
mongoimport --db genshin --collection player_inventories --file mongodb_data/player_inventories.json --jsonArray
mongoimport --db genshin --collection combats --file mongodb_data/combats.json --jsonArray
mongoimport --db genshin --collection player_stats --file mongodb_data/player_stats.json --jsonArray
mongoimport --db genshin --collection game_data --file mongodb_data/game_data.json --jsonArray

# Create indexes (see index_instructions/)
mongosh genshin
db.game_data.createIndex({ "element": 1, "type": 1 })
db.player_characters.createIndex({ "level": 1, "constellations": 1 })
# ... more indexes

# Run queries (see Operaciones_CRUD.txt)
```

---

## 🔄 Database Schema Evolution

### From Relational to XML
**Simplifications:**
- ELEMENTO, TIPO_ARMA, TIPO_ARTEFACTO converted from entities to attributes
- Reduced JOIN complexity through hierarchical nesting
- Natural representation of one-to-many relationships

**Enhancements:**
- Added character skills and abilities as nested elements
- Flexible artifact substat representation
- Self-documenting structure

### From XML to MongoDB
**Optimizations:**
- Query-driven collection design based on access patterns
- Embedded documents for atomic operations (character builds)
- Computed fields for frequent analytics
- Reference pattern for shared master data

**Strategic Decisions:**
- Denormalization for read-heavy workloads
- Pre-aggregated statistics in player_stats
- Polymorphic game_data collection for flexible schema

---

## 📊 Performance Comparisons

| Operation | SQL (Part 1) | XQuery (Part 2) | MongoDB (Part 3) |
|-----------|-------------|----------------|------------------|
| **Get player profile** | Fast (single query) | Moderate (doc parsing) | Very Fast (single doc) |
| **Character with full build** | Moderate (5+ JOINs) | Fast (single doc) | Very Fast (embedded) |
| **Aggregate combat stats** | Fast (GROUP BY) | Moderate (FLOWR) | Very Fast (pipeline) |
| **Find by nested criteria** | Complex (subqueries) | Natural (XPath) | Natural (dot notation) |
| **Update equipment** | Moderate (triggers) | Manual (rewrite doc) | Fast (atomic update) |
| **Schema evolution** | Complex (migrations) | Easy (validation only) | Very Easy (schemaless) |

---

## 📖 Documentation

Each part includes a comprehensive PDF report (in Spanish) covering:
- **Part 1:** ER modeling, SQL schema design, trigger implementation
- **Part 2:** XML structure, DTD/XSD validation, XQuery operations
- **Part 3:** MongoDB collection design, indexing strategies, aggregation framework

---

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ **Data modeling** across multiple paradigms
- ✅ **Query optimization** techniques
- ✅ **Schema design** trade-offs and decisions
- ✅ **Data transformation** and migration strategies
- ✅ **Performance tuning** with indexes and aggregations
- ✅ **Real-world application** of database concepts to gaming systems

---

## 🤝 Contributing

This is an academic project, but suggestions and improvements are welcome! Feel free to:
- Open issues for bugs or unclear documentation
- Suggest additional queries or analyses
- Propose optimizations or alternative designs

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Genshin Impact** by miHoYo/HoYoverse for game mechanics inspiration
- **Universidad Rey Juan Carlos** for academic guidance
- Data sourced from [genshin-db](https://github.com/theBowja/genshin-db) and official game resources

---

## 📞 Contact

**Joaquín Joya Cacín**
Universidad Rey Juan Carlos
Grado en Diseño y Desarrollo de Videojuegos

---

*Built with ❤️ for understanding multi-model data management*
