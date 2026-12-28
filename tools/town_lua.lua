-- Runs one of NetHack's special-level files (dat/minetn-N.lua, dat/minend-N.lua)
-- with a recording stand-in for the level-description API and prints JSON:
-- the fixed map (if any), nested rooms, features, altars, doors, regions and
-- monsters. tools/brief_fig_townmaps.py turns that into the tty views.
-- usage: lua tools/town_lua.lua path/to/minetn-N.lua
local R = {rooms = {}, features = {}, altars = {}, doors = {}, regions = {}, monsters = {}, stairs = {}, objects = {}}
local stack = {}
local ignore = 0
local function cur() return stack[#stack] end

local dummy
dummy = setmetatable({}, {
  __index = function(_, k) return function() return dummy end end,
  __band = function() return dummy end, __bor = function() return dummy end,
  __call = function() return dummy end,
})
des = setmetatable({}, {__index = function() return function() end end})
selection = setmetatable({}, {__index = function() return function() return dummy end end})
function percent(n) return n >= 50 end
function shuffle(t) end
function monkfoodshop() return "food shop" end
align = {"lawful", "neutral", "chaotic"}
math.random = function(a, b) return a or 1 end

local function xy(a, b)
  if type(a) == "table" then return a[1] or a.x, a[2] or a.y end
  return a, b
end

function des.map(t)
  local s = type(t) == "table" and t.map or t
  R.map = s
  if type(t) == "table" then R.mapalign = {t.halign, t.valign} end
end
function des.room(t)
  t = t or {}
  if t.chance and t.chance < 50 then return end
  local top = (#stack == 0)
  local r = {type = t.type or "ordinary", x = t.x, y = t.y, w = t.w, h = t.h, lit = t.lit,
             rooms = {}, doors = {}, features = {}, altars = {}, monsters = {}, stairs = {}}
  if top and not t.w then ignore = ignore + 1 end   -- random rooms elsewhere on the level
  if ignore == 0 then
    local p = cur()
    if p then p.rooms[#p.rooms + 1] = r else R.rooms[#R.rooms + 1] = r end
  end
  stack[#stack + 1] = r
  if t.contents then t.contents() end
  stack[#stack] = nil
  if top and not t.w then ignore = ignore - 1 end
end
function des.door(a, b, c)
  if ignore > 0 then return end
  local r = cur()
  if type(a) == "table" then
    if r then r.doors[#r.doors + 1] = {state = a.state, wall = a.wall, pos = a.pos}
    else R.doors[#R.doors + 1] = {state = a.state, x = a.x, y = a.y} end
  else
    R.doors[#R.doors + 1] = {state = a, x = b, y = c}
  end
end
function des.feature(name, a, b)
  if ignore > 0 then return end
  local x, y = xy(a, b)
  local r = cur()
  local f = {name = name, x = x, y = y}
  if r then r.features[#r.features + 1] = f else R.features[#R.features + 1] = f end
end
function des.altar(t)
  if ignore > 0 then return end
  local r = cur()
  local f = {x = t.x, y = t.y, align = t.align, type = t.type}
  if r then r.altars[#r.altars + 1] = f else R.altars[#R.altars + 1] = f end
end
function des.stair(dir, a, b)
  if ignore > 0 then return end
  local x, y = xy(a, b)
  R.stairs[#R.stairs + 1] = {dir = dir, x = x, y = y}
end
function des.region(t, state)
  if ignore > 0 then return end
  if type(t) == "table" and type(t.type) == "string" and type(t.region) == "table" then
    local g = t.region
    R.regions[#R.regions + 1] = {type = t.type, x1 = g[1], y1 = g[2], x2 = g[3], y2 = g[4]}
  end
end
function des.monster(a, b, c)
  if ignore > 0 then return end
  local m = {}
  if type(a) == "table" then
    m.id = a.id or a.class; m.peaceful = a.peaceful
    if a.x then m.x, m.y = a.x, a.y end
  else
    m.id = a
    if type(b) == "number" then m.x, m.y = b, c end
  end
  local r = cur()
  if r then r.monsters[#r.monsters + 1] = m else R.monsters[#R.monsters + 1] = m end
end
function des.object(a, b, c)
  if ignore > 0 then return end
  local t = type(a) == "table" and a or {id = a}
  local x, y
  if type(b) == "table" then x, y = b[1], b[2] elseif type(b) == "number" then x, y = b, c end
  if t.coord and type(t.coord) == "table" then x, y = t.coord[1], t.coord[2] end
  if t.x then x, y = t.x, t.y end
  R.objects[#R.objects + 1] = {id = t.id, x = x, y = y, montype = t.montype}
end

local function ser(v)
  local t = type(v)
  if t == "nil" then return "null" end
  if t == "boolean" or t == "number" then return tostring(v) end
  if t == "string" then return '"' .. v:gsub('\\', '\\\\'):gsub('"', '\\"'):gsub('\n', '\\n') .. '"' end
  if t == "table" then
    if #v > 0 or next(v) == nil then
      local o = {}
      for i = 1, #v do o[i] = ser(v[i]) end
      return "[" .. table.concat(o, ",") .. "]"
    end
    local o = {}
    for k, val in pairs(v) do o[#o + 1] = ser(tostring(k)) .. ":" .. ser(val) end
    table.sort(o)
    return "{" .. table.concat(o, ",") .. "}"
  end
  return "null"
end

dofile(arg[1])
print(ser(R))
