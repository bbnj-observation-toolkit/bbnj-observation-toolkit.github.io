-- Normalise the BBNJ guidelines docx for the Zensical site.
-- Pass 1: some bullet points in the source are styled as headings
-- (sections 2.9.3 and 2.9.6). Unnumbered "headings" longer than a normal
-- title are turned back into bullet lists; empty headings are dropped.
local function is_fake_heading(b)
  if b.t ~= "Header" then return false end
  local t = pandoc.utils.stringify(b.content)
  return not t:match("^%d") and #t > 100
end

local fix_fake_headings = {
  Blocks = function(blocks)
    local out, items = pandoc.Blocks{}, {}
    local function flush()
      if #items > 0 then out:insert(pandoc.BulletList(items)); items = {} end
    end
    for _, b in ipairs(blocks) do
      if b.t == "Header" and pandoc.utils.stringify(b.content):match("^%s*$") then
        -- drop empty heading
      elseif is_fake_heading(b) then
        local t = pandoc.utils.stringify(b.content)
        if t:match("^Where possible, molecular") then
          flush(); out:insert(pandoc.Para(b.content))
        else
          table.insert(items, { pandoc.Plain(b.content) })
        end
      else
        flush(); out:insert(b)
      end
    end
    flush()
    return out
  end
}

local last_numbered = 1

local function heading_level(text)
  if text:match("^%d+%.%d+%.%d+") then return 3 end      -- 2.1.1  -> H3 (chapter subsection; becomes H2 after split)
  if text:match("^%d+%.%d+[%s%.]") then return 2 end     -- 2.1    -> chapter
  if text:match("^%d+%.%s") then return 1 end            -- 2.     -> part
  return nil
end

local normalise = {}
function normalise.Header(h)
  local text = pandoc.utils.stringify(h.content)
  local lvl = heading_level(text)
  if lvl then
    last_numbered = lvl
    h.level = lvl
    -- "2.5.2." -> "2.5.2", "1." -> "1"
    local first = h.content[1]
    if first and first.t == "Str" then
      first.text = first.text:gsub("%.$", "")
    end
  elseif h.level == 1 then
    h.level = 0                                         -- document title, handled by splitter
  else
    h.level = math.min(last_numbered + 1, 6)
  end
  h.identifier = ""
  return h
end

function normalise.Underline(u) return u.content end

function normalise.Span(s)
  if s.classes:includes("mark") then
    local out = { pandoc.RawInline("html", "<mark>") }
    for _, i in ipairs(s.content) do table.insert(out, i) end
    table.insert(out, pandoc.RawInline("html", "</mark>"))
    return out
  end
  return s.content
end

function normalise.LineBreak() return pandoc.RawInline("html", "<br>") end

return { fix_fake_headings, normalise }
