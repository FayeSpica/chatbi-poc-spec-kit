# Feature Specification: ChatBI - Natural Language to SQL Query System

**Feature Branch**: `002-chatbi-chatbi-server`  
**Created**: 2025-10-15  
**Status**: Draft  
**Input**: User description: "构建一个chatbi项目框架，包含chatbi-server/chatbi-ui，调用本地的ollama，以及docker-compose启动的MySQL完成自然语言转语义SQL，再由语义SQL生成具体SQL的问数项目，需要有对MySQL数据库的管理能力，可以根据数据库表进行语义建模。需要有基础登录能力，分reader/admin用户权限，reader可以进行问数对话，admin可以进行语义建模管理"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Authentication and Role-Based Access (Priority: P1)

Users need to securely log into the ChatBI system with different permission levels to access appropriate features based on their role (reader or admin).

**Why this priority**: Authentication is the foundation that enables all other features. Without proper access control, we cannot safely allow readers to query data or admins to manage semantic models. This must be implemented first as it gates all other functionality.

**Independent Test**: Can be fully tested by creating user accounts with different roles, logging in, and verifying that each role can only access their permitted features. Delivers a secure foundation for the system.

**Acceptance Scenarios**:

1. **Given** a user has valid reader credentials, **When** they log in, **Then** they are authenticated and granted access to the query interface only
2. **Given** a user has valid admin credentials, **When** they log in, **Then** they are authenticated and granted access to both query interface and semantic model management
3. **Given** a user enters invalid credentials, **When** they attempt to log in, **Then** they receive an error message and remain unauthenticated
4. **Given** a reader user is authenticated, **When** they attempt to access admin features, **Then** they receive an access denied message
5. **Given** a user session expires, **When** they attempt to perform any action, **Then** they are prompted to log in again

---

### User Story 2 - Natural Language Data Querying (Priority: P2)

Readers need to ask questions about data in plain language and receive accurate SQL query results without knowing SQL syntax.

**Why this priority**: This is the core value proposition of ChatBI - enabling non-technical users to query databases using natural language. Once authentication is in place, this delivers immediate business value.

**Independent Test**: Can be tested by having a reader user ask various natural language questions and verifying that they receive correct data results. Delivers the primary user value of the system.

**Acceptance Scenarios**:

1. **Given** a reader is logged in, **When** they type "show me total sales by region", **Then** the system converts this to SQL, executes it, and displays results in a readable format
2. **Given** a reader asks a question, **When** the semantic layer has relevant mappings, **Then** the natural language is first converted to semantic SQL using the semantic model
3. **Given** semantic SQL is generated, **When** the system processes it, **Then** it converts semantic SQL to actual database-specific SQL for execution
4. **Given** a query is executed successfully, **When** results are returned, **Then** they are displayed in both tabular and visualized formats where appropriate
5. **Given** a reader asks an ambiguous question, **When** the system cannot confidently interpret it, **Then** the system asks clarifying questions
6. **Given** a query fails to execute, **When** an error occurs, **Then** the user receives a friendly explanation without technical jargon
7. **Given** a reader has an ongoing conversation, **When** they ask a follow-up question, **Then** the system maintains context from previous queries in the session

---

### User Story 3 - Database Connection Management (Priority: P3)

Admins need to connect ChatBI to one or more databases and manage these connections to enable querying.

**Why this priority**: While important, this is a setup task that can be done once during initial configuration. It's less urgent than authentication and querying, but necessary for the system to function.

**Independent Test**: Can be tested by having an admin add, test, and remove database connections. Delivers the ability to connect to data sources.

**Acceptance Scenarios**:

1. **Given** an admin is logged in, **When** they provide valid database connection details, **Then** the system successfully connects and validates the connection
2. **Given** a database connection is established, **When** the system analyzes it, **Then** it discovers and lists all tables, columns, and relationships
3. **Given** an admin views database connections, **When** they request connection details, **Then** they see status, table count, and last connection time
4. **Given** an admin selects a database, **When** they view its schema, **Then** they see all tables with their columns, types, and relationships
5. **Given** invalid connection credentials are provided, **When** an admin attempts to connect, **Then** they receive a clear error message with guidance

---

### User Story 4 - Semantic Model Management (Priority: P4)

Admins need to create and manage semantic models that map business terminology to database structures, improving the accuracy of natural language queries.

**Why this priority**: This enhances query accuracy but isn't required for basic functionality. The system can work with direct table/column names initially, making this a refinement feature.

**Independent Test**: Can be tested by having an admin create semantic models, then verifying that readers' natural language queries utilize these models for more accurate results. Delivers improved query accuracy through business-friendly terminology.

**Acceptance Scenarios**:

1. **Given** an admin views a database table, **When** they create a semantic entity, **Then** they can define business-friendly names and descriptions for tables
2. **Given** an admin creates a semantic entity, **When** they map columns, **Then** they can assign business terms (e.g., "customer name" for "cust_nm" column)
3. **Given** an admin defines semantic relationships, **When** they specify how entities relate, **Then** the system can join tables automatically in queries
4. **Given** a semantic model exists, **When** a reader asks a question using business terms, **Then** the system maps these to the correct database structures
5. **Given** an admin modifies a semantic model, **When** they save changes, **Then** all subsequent queries use the updated model immediately
6. **Given** multiple semantic interpretations are possible, **When** an admin defines priorities, **Then** the system uses the highest priority interpretation
7. **Given** an admin creates calculated fields, **When** users query them, **Then** the system generates the appropriate SQL expressions

---

### User Story 5 - Query History and Management (Priority: P5)

Users need to view their previous queries and results to track their analysis work and reuse successful queries.

**Why this priority**: This is a convenience feature that improves user experience but isn't essential for core functionality. It can be added after the main query features are working.

**Independent Test**: Can be tested by executing several queries and verifying they appear in history, can be searched, and can be re-executed. Delivers improved productivity through query reuse.

**Acceptance Scenarios**:

1. **Given** a user has executed queries, **When** they view their query history, **Then** they see all previous questions, timestamps, and result summaries
2. **Given** a user views query history, **When** they select a previous query, **Then** they can view the full results again
3. **Given** a user finds a useful query, **When** they save it as a favorite, **Then** it appears in their favorites list for quick access
4. **Given** a user has many historical queries, **When** they search by keyword, **Then** they find relevant past queries
5. **Given** an admin user views history, **When** they access admin features, **Then** they can see query history across all users for monitoring purposes

---

### Edge Cases

- What happens when the database connection is lost during query execution?
- How does the system handle queries that would take excessively long to execute or return massive datasets?
- What happens when a user asks a question about tables/data that don't exist?
- How does the system handle ambiguous questions that could map to multiple valid SQL queries?
- What happens when semantic models conflict or have circular references?
- How does the system handle special characters or SQL injection attempts in natural language input?
- What happens when database schema changes after semantic models are created?
- How does the system handle concurrent query executions from multiple users?
- What happens when language model service is unavailable or returns errors?
- How does the system handle queries involving tables the user shouldn't have access to?

## Requirements *(mandatory)*

### Functional Requirements

#### Authentication & Authorization

- **FR-001**: System MUST support user authentication with username and password
- **FR-002**: System MUST enforce role-based access control with two distinct roles: reader and admin
- **FR-003**: System MUST allow admin users to create, modify, and delete user accounts
- **FR-004**: System MUST restrict reader users to query interface access only
- **FR-005**: System MUST grant admin users access to both query interface and administrative features
- **FR-006**: System MUST maintain secure session management with automatic timeout after inactivity
- **FR-007**: System MUST log all authentication attempts and access control decisions

#### Natural Language Query Processing

- **FR-008**: System MUST accept natural language questions as text input
- **FR-009**: System MUST convert natural language to semantic SQL when semantic models are available
- **FR-010**: System MUST convert semantic SQL to database-specific executable SQL
- **FR-011**: System MUST execute generated SQL against the connected database
- **FR-012**: System MUST display query results in a user-friendly tabular format
- **FR-013**: System MUST maintain conversation context within a session to handle follow-up questions
- **FR-014**: System MUST provide feedback on query execution progress for long-running queries
- **FR-015**: System MUST handle query errors gracefully with user-friendly error messages
- **FR-016**: System MUST prevent execution of queries that could modify or delete data (read-only queries only)
- **FR-017**: System MUST support result pagination for large datasets

#### Database Management

- **FR-018**: System MUST allow admin users to configure database connections
- **FR-019**: System MUST support connections to MySQL databases
- **FR-020**: System MUST validate database connections before saving configuration
- **FR-021**: System MUST discover and catalog database schema (tables, columns, data types, relationships)
- **FR-022**: System MUST refresh schema information when database structure changes
- **FR-023**: System MUST support multiple database connections
- **FR-024**: System MUST allow admin users to test database connectivity
- **FR-025**: System MUST securely store database credentials

#### Semantic Model Management

- **FR-026**: System MUST allow admin users to create semantic entities mapped to database tables
- **FR-027**: System MUST allow admin users to define business-friendly names for tables and columns
- **FR-028**: System MUST allow admin users to specify relationships between semantic entities
- **FR-029**: System MUST allow admin users to create calculated fields with custom expressions
- **FR-030**: System MUST validate semantic model definitions for consistency
- **FR-031**: System MUST support versioning of semantic models to track changes
- **FR-032**: System MUST allow admin users to set synonyms for business terms
- **FR-033**: System MUST utilize semantic models during natural language to SQL conversion

#### Query History & Management

- **FR-034**: System MUST record all executed queries with timestamp, user, question, and results summary
- **FR-035**: System MUST allow users to view their own query history
- **FR-036**: System MUST allow users to search their query history by keyword
- **FR-037**: System MUST allow users to re-execute previous queries
- **FR-038**: System MUST allow users to save queries as favorites
- **FR-039**: System MUST allow admin users to view query history across all users

#### System Integration

- **FR-040**: System MUST integrate with a language model service for natural language understanding
- **FR-041**: System MUST handle language model service unavailability gracefully
- **FR-042**: System MUST log all system events for debugging and monitoring
- **FR-043**: System MUST support deployment via container orchestration
- **FR-044**: System MUST provide health check endpoints for monitoring

### Key Entities

- **User**: Represents system users with authentication credentials, role (reader/admin), and personal settings
- **Database Connection**: Represents connection to a MySQL database with credentials, schema metadata, and connection status
- **Semantic Entity**: Represents a business concept mapped to one or more database tables with business-friendly naming
- **Semantic Attribute**: Represents a business field mapped to database column(s) with data type and description
- **Semantic Relationship**: Represents how semantic entities relate to each other, defining join conditions
- **Query Session**: Represents a user's conversation session with context history for follow-up questions
- **Query Record**: Represents a single natural language question with its generated SQL, execution status, and results
- **Calculated Field**: Represents a virtual field defined by an expression combining other fields

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Reader users can ask natural language questions and receive accurate results within 5 seconds for 90% of queries
- **SC-002**: System achieves 85% accuracy in converting natural language to correct SQL for common business questions
- **SC-003**: Admin users can create a complete semantic model for a 20-table database within 2 hours
- **SC-004**: System supports at least 50 concurrent users without performance degradation
- **SC-005**: 80% of reader users successfully complete their data query tasks on first attempt without requesting help
- **SC-006**: System maintains 99% uptime during business hours
- **SC-007**: Natural language query accuracy improves to 95% when semantic models are properly configured
- **SC-008**: Database schema changes are detected and reflected in the system within 5 minutes
- **SC-009**: Average time from login to first query result is under 30 seconds for trained users
- **SC-010**: System reduces the need for SQL knowledge among business analysts by 90%

## Assumptions

- Users have basic familiarity with their business data and can formulate questions clearly
- Database schemas are reasonably normalized and follow common naming conventions
- Language model service has adequate capacity to handle expected query volume
- Databases have appropriate indexes for query performance
- Network connectivity between system components is reliable
- Database user credentials have read-only permissions for security
- Initial semantic model creation is done by users who understand both business terminology and database structure
- Query result sets will typically be under 10,000 rows
- System will be deployed in a trusted network environment or with appropriate network security

## Out of Scope

- Support for databases other than MySQL (future enhancement)
- Query result visualization beyond basic tables (future enhancement)
- Scheduled/automated queries (future enhancement)
- Data export to external formats like Excel/CSV (future enhancement)
- Multi-language support for non-English queries (future enhancement)
- Advanced analytics or statistical functions (future enhancement)
- Real-time streaming data queries (future enhancement)
- Data modification operations (INSERT, UPDATE, DELETE)
- Database administration functions (schema changes, user management)
- Integration with BI tools like Tableau or Power BI
