# Community Bug Tracker - Multi-Game Support

## Previous Phases ✅
- [x] All previous phases completed (auth, roles, bug forms, ratings, tags, BBCode, search, etc.)

## Phase 6: Multi-Game Architecture & Game Directory ✅
- [x] Create GameState with game data model (id, name, description, image_url, creator_id, created_at)
- [x] Add games list to state, add/search/display games on main page
- [x] Redesign index page as game directory: search bar, game cards grid, "Add Game" modal
- [x] Move bug directory to /game/[game_id] route with game-scoped bug filtering
- [x] Scope all bug data per game (bugs, solutions, ratings, discussions tied to game_id)
- [x] Update navbar and navigation to reflect game context

## Phase 7: Game Detail Integration & Data Scoping ✅
- [x] Update bug report form to associate bugs with current game
- [x] Update bug detail page route to /game/[game_id]/bug/[bug_id]
- [x] Update discussion page route to /game/[game_id]/bug/[bug_id]/discuss
- [x] Update dashboard to show stats per game or global
- [x] Update archive page to be game-scoped
- [x] Ensure all filters, search, and sorting work within game scope

## Phase 8: Polish & Cross-Game Features ✅
- [x] Game cards show bug count, critical count, latest activity
- [x] Game search/filter on main page
- [x] Global dashboard option showing cross-game stats
- [x] Navigation breadcrumbs (Home > Game > Bug)
- [x] Ensure admin/archive pages work with multi-game context
