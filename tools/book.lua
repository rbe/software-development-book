-- Adapts the Markdown of the book to the four output formats, for the English and the German edition.
local html  = FORMAT:match('html')
local latex = FORMAT:match('latex')
local docx  = FORMAT:match('docx')
local odt   = FORMAT:match('odt') or FORMAT:match('opendocument')
local str   = pandoc.utils.stringify

-- The words that the filter itself writes. The metadata file of the edition sets "lang".
local WORDS = {
  en = {chapter = 'Chapter', glossary = 'Glossary', at_the_end = 'at the end', part = 'part',
        all_systems = 'all systems',
        intro = 'These are the terms that occur in this part, with their German names and the chapter ' ..
                'that explains them. The chapter numbers are those of the whole book.'},
  de = {chapter = 'Kapitel', glossary = 'Glossar', at_the_end = 'am Ende', part = 'Teil',
        all_systems = 'alle Systeme',
        intro = 'Hier stehen die Begriffe, die in diesem Teil vorkommen, mit der englischen Bezeichnung und dem ' ..
                'Kapitel, das sie erklärt. Die Kapitelnummern gelten für das ganze Buch.',
        untranslated = 'Dieses Kapitel ist noch nicht übersetzt. Hier steht der englische Text.'},
}
local lang, words

-- Numbers. The Markdown files hold labels, and this pass turns them into numbers.
-- chapters/order.txt gives the order of the chapters and the parts they belong to.
-- "@memory" becomes the number of the chapter in chapters/memory, "@some-heading" the number of
-- the section with this heading, and "@one-byte" the number of the figure images/one-byte.svg.
-- Both editions use the same labels: a German heading names the English one, "## Titel {#some-heading}",
-- and "one-byte.de.svg" has the label of "one-byte.svg".
-- With "-M part=2", only this part remains, with the numbers of the whole book and a glossary of
-- its own terms.
local function read_order()
  local chapters, parts = {}, {}
  for line in io.lines('chapters/order.txt') do
    local title = line:match('^#%s*(.-)%s*$')
    if title then
      -- "Part I: English title | Teil I: German title"
      local english, german = title:match('^(.-)%s*|%s*(.+)$')
      parts[#parts + 1] = lang == 'de' and german or english or title
    elseif line:match('%S') then chapters[#chapters + 1] = {label = line:match('%S+'), part = #parts} end
  end
  return chapters, parts
end

local function caption(b, prev)
  return b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Emph'
         and (str(b):match('^Figure[ :]') or str(b):match('^Abbildung[ :]')) and prev and prev.t == 'Figure'
end

-- The name of a part in a sentence: "part III" from "Part III: Turning ideas into software fast"
local function part_name(title)
  return title:match('^[^:]+'):gsub('^%a+', words.part)
end

-- Does the text use the term? Endings are allowed, so that "Relationale Datenbank" also finds
-- "relationalen Datenbanken", and "library" finds "libraries".
local function uses(text, term)
  local pattern = {}
  for w in term:gmatch('%S+') do
    if lang == 'de' then w = w:gsub('e$', '') end
    w = w:gsub('%p', '%%%0')
    if lang == 'en' then w = w:gsub('y$', '[yi]') end
    if #pattern == 0 and (lang == 'en' or term:find(' ')) then
      w = w:gsub('^%a', function(a) return '[' .. a:upper() .. a:lower() .. ']' end)
    end
    pattern[#pattern + 1] = w .. '%l?%l?'
  end
  return text:find('%f[%w\128-\255%-]' .. table.concat(pattern, '%s') .. '%f[^%w\128-\255%-]') ~= nil
end

-- These terms are also everyday words ("a tree in the garden"). Before
-- the part that explains them, they count only when the text names them in bold.
-- The sixth field of the glossary names the languages in which that holds.
local function read_everyday()
  local everyday = {}
  for line in io.lines('chapters/glossary/scripts/glossary.txt') do
    local english, german, languages = line:match('^[^|]*|([^|]*)|([^|]*)|[^|]*|[^|]*|([^|]*)$')
    if languages and languages:find(lang) then everyday[lang == 'de' and german or english] = true end
  end
  return everyday
end

-- The glossary of a single part: an unnumbered chapter with the terms that this part explains or uses.
local function part_glossary(blocks, text, bold, chapters, parts, only)
  local out, letter, everyday = pandoc.Blocks{}, nil, read_everyday()
  out:insert(pandoc.Header(1, words.glossary, pandoc.Attr('chapter-glossary', {'unnumbered'})))
  out:insert(pandoc.Para(pandoc.Inlines(words.intro)))
  for _, b in ipairs(blocks) do
    if b.t == 'Header' then letter = b.level == 3 and b or nil end
    local first = b.t == 'Para' and b.content[1]
    local source = b.t == 'Para' and b.content[#b.content]
    local n = first and first.t == 'Strong' and source.t == 'Emph'
              and tonumber(str(source):match('^' .. words.chapter .. ' (%d+)$'))
    if n then
      local part, term = chapters[n].part, str(first)
      local guess = part > only and everyday[term]
      if part == only or bold[term] or not guess and uses(text, term) then
        if part ~= only then
          source.content:extend(pandoc.Inlines(' in ' .. part_name(parts[part])))
        end
        if letter then out:insert(letter); letter = nil end
        out:insert(b)
      end
    end
  end
  return out
end

-- In the PDF of a single part, a reference to another part names it: "chapters 28 and 30 in part III".
-- References joined by "," or "and" form a group. The part stands once for neighbours in the same
-- part, and not at all where the paragraph names it anyway. part(el) is the part a reference leads to.
local joints = {[','] = true, ['and'] = true, ['or'] = true, ['to'] = true, ['und'] = true, ['oder'] = true, ['bis'] = true}
local function name_parts(list, part, parts, only)
  local out, group, text = pandoc.Inlines{}, {}, str(list):gsub('Part ', 'part ')
  local function close()
    local mixed = false
    for _, ref in ipairs(group) do mixed = mixed or ref.part ~= only end
    for i = #group, 1, -1 do
      local name = part_name(parts[group[i].part])
      if mixed and not (group[i + 1] and group[i + 1].part == group[i].part)
         and not text:find(name .. '%f[^%w]') then
        out:insert(group[i].at + 1, pandoc.Str(' in ' .. name:gsub(' ', '\u{A0}')))
      end
    end
    group = {}
  end
  for _, el in ipairs(list) do
    if part(el) then group[#group + 1] = {part = part(el), at = #out + 1}
    elseif el.t ~= 'Space' and el.t ~= 'SoftBreak' and not joints[str(el)] then
      close()
    end
    out:insert(el)
  end
  close()
  return out
end

-- In the German edition, the English text stands in for a chapter that is not translated yet.
local function untranslated(c)
  local file = PANDOC_STATE.input_files[c]
  return words.untranslated and file and not file:match('%.de%.md$')
end

-- Links. Whatever refers to something can be followed, in every format:
--   "chapter @memory", "figure @one-byte"    the chapter, the section or the figure
--   "[the next section](#some-heading)"      a heading of the same chapter
--   "[the last chapter](#chapter-memory)"    a chapter, in words of your own
--   "[3]" and "[1, 4]"                       the entry in the sources of the chapter
--   "part II", and "part B" of an exercise   the part of the book or of the exercise
--   a term in bold or under "New terms"      its entry in the glossary
--   `text.py`, and the mark beside a program  the file in the repository with all programs
-- The PDF of a single part leaves out the links that lead to another part.
local PROGRAMS = 'https://github.com/rbe/software-development-examples/'
local NEW_TERMS = {['New terms'] = 'Short', ['Neue Begriffe'] = 'Kurze'}
local SOURCES = {['Sources'] = true, ['Quellen'] = true}
local ROMAN = {I = 1, II = 2, III = 3, IV = 4, V = 5}

local function slug(text) return (text:lower():gsub('[^%w\128-\255]+', '-'):gsub('^%-', ''):gsub('%-$', '')) end

-- Is there a program chapters/LABEL/code/NAME in the repository of the examples?
local function is_program(label, name)
  if not name:match('^[%w_][%w_./-]*$') or name:find('..', 1, true) or name:match('^bin/') or name:match('^target/') then return false end
  local file = io.open('chapters/' .. label .. '/code/' .. name)
  local found = file and file:read(0) ~= nil
  if file then file:close() end
  return found
end
local function program_url(label, name) return PROGRAMS .. 'blob/main/' .. label .. '/' .. name end

-- Give every place an id: terms of the glossary, sources and the parts of the exercises.
-- Returns for each chapter its headings, sources and exercise parts, and the entry of each term.
local function add_ids(blocks, chapter_of, chapters)
  local places, terms = {}, {}
  for c = 1, #chapters do places[c] = {headings = {}, sources = 0, parts = {}} end
  local in_sources = false
  for i, b in ipairs(blocks) do
    local c = chapter_of[i]
    local place, label = places[c], chapters[c].label
    local first = b.t == 'Para' and b.content[1]
    if b.t == 'Header' then
      in_sources = SOURCES[str(b)] or false
      if b.level == 1 then b.identifier = 'chapter-' .. label
      else
        -- pandoc adds "-1" to the second heading with the same text; a chapter still finds its own
        local plain = b.identifier:gsub('%-%d+$', '')
        place.headings[b.identifier] = b.identifier
        place.headings[plain] = place.headings[plain] or b.identifier
        local letter = str(b):match('^Part ([A-H]):') or str(b):match('^Teil ([A-H]):')
        if letter then place.parts[letter] = b.identifier end
      end
    elseif in_sources and b.t == 'OrderedList' then
      for n, item in ipairs(b.content) do
        local id = label .. '-source-' .. n
        item[1].content:insert(1, pandoc.Span({}, pandoc.Attr(id)))
        place.sources = n
      end
    elseif first and first.t == 'Strong' then
      local letter = str(first):match('^Part ([A-H])%f[%W]') or str(first):match('^Teil ([A-H])%f[%W]')
      if letter and not place.parts[letter] then
        place.parts[letter] = label .. '-part-' .. letter:lower()
        first.content = {pandoc.Span(first.content, pandoc.Attr(place.parts[letter], {'place'}))}
      elseif label == 'glossary' and b.content[#b.content].t == 'Emph' then
        local term, other = str(first), str(b):match('^[^(]*(%b()).') 
        local id = 'term-' .. slug(term)
        terms[term] = id
        if other and not terms[other:sub(2, -2)] then terms[other:sub(2, -2)] = id end
        first.content = {pandoc.Span(first.content, pandoc.Attr(id))}
      end
    end
    blocks[i] = b
  end
  return places, terms
end

local function number(doc)
  lang = str(doc.meta.lang or 'en'):sub(1, 2)
  words = WORDS[lang]
  local chapters, parts = read_order()
  local numbers, part_of, double, errors, ids = {}, {}, {}, {}, {}
  local c, s, f, chapter_of = 0, 0, 0, {}  -- chapter, section, figure
  local function define(label, n, id)
    if numbers[label] then double[label] = true end
    numbers[label], part_of[label], ids[label] = n, chapters[c].part, id
  end

  -- Collect all numbers and write them into headings and captions. LaTeX numbers headings itself.
  for i, b in ipairs(doc.blocks) do
    if b.t == 'Header' and b.level == 1 then
      c, s, f = c + 1, 0, 0
      if not chapters[c] then error('More chapters than lines in chapters/order.txt') end
      define(chapters[c].label, tostring(c), 'chapter-' .. chapters[c].label)
      if not latex then b.content = pandoc.Inlines(words.chapter .. ' ' .. c .. ': ') .. b.content end
    elseif b.t == 'Header' and b.level == 2 and not b.classes:includes('unnumbered') then
      s = s + 1
      define(b.identifier, c .. '.' .. s, b.identifier)
      if not latex then b.content = pandoc.Inlines(c .. '.' .. s .. ' ') .. b.content end
    elseif caption(b, doc.blocks[i - 1]) then
      f = f + 1
      doc.blocks[i - 1]:walk{Image = function(img)
        local name = img.src:match('([^/]+)%.svg$') or img.src
        name = name:gsub('%.de$', '')
        define(name, c .. '.' .. f, 'figure-' .. name)
        doc.blocks[i - 1].identifier = 'figure-' .. name
      end}
      b.content[1].content[1] = pandoc.Str(str(b):match('^%a+') .. ' ' .. c .. '.' .. f .. ':')
    end
    doc.blocks[i], chapter_of[i] = b, c
  end
  if c ~= #chapters then error('Fewer chapters than lines in chapters/order.txt') end
  local places, terms = add_ids(doc.blocks, chapter_of, chapters)

  -- Replace the labels. Pandoc reads "@label" in the text as a citation.
  local function resolve(label)
    if not numbers[label] then
      errors[#errors + 1] = 'unknown label @' .. label
    elseif double[label] or numbers[label .. '-1'] then
      -- pandoc adds "-1" to the second heading with the same text
      errors[#errors + 1] = 'label @' .. label .. ' fits several places'
    end
    return numbers[label] or '??'
  end
  local chapters_by_label = {}
  for _, chapter in ipairs(chapters) do chapters_by_label[chapter.label] = true end
  local function in_code(el)
    el.text = el.text:gsub('(%a+ )@([^%s%.,;:%)"]+)', function(word, label)
      local w = word:lower()
      if w:match('^chapter') or w:match('^section') or w:match('^kapitel') or w:match('^abschnitt') then
        return word .. resolve(label)
      end
    end)
    return el
  end
  local only = doc.meta.part and tonumber(str(doc.meta.part))
  if only then
    local function part(el)
      local label = el and el.t == 'Cite' and el.citations[1].id
      return label and label ~= 'glossary' and part_of[label]
    end
    local filter = {Inlines = function(list)
      -- "in the glossary (chapter @glossary)." becomes "in the glossary at the end."
      for i = #list - 3, 1, -1 do
        if (str(list[i]) == '(chapter' or str(list[i]) == '(Kapitel') and list[i + 2].t == 'Cite'
           and list[i + 2].citations[1].id == 'glossary' then
          list[i] = pandoc.Str(words.at_the_end .. str(list[i + 3]):gsub('^%)', ''))
          for _ = 1, 3 do list:remove(i + 1) end
        end
      end
      return name_parts(list, part, parts, only)
    end}
    for i, b in ipairs(doc.blocks) do
      local chapter = chapters[chapter_of[i]]
      if chapter.part == only and chapter.label ~= 'glossary' then doc.blocks[i] = pandoc.Blocks{b}:walk(filter)[1] end
    end
  end
  -- The number for a label, with the text around it in the same word
  local function numbered(cite, wrap)
    local label = cite.citations[1].id
    local n, out = resolve(label), pandoc.Inlines{}
    for _, t in ipairs(cite.content) do
      local from, to = str(t):find('@' .. label, 1, true)
      if from then
        if from > 1 then out:insert(pandoc.Str(str(t):sub(1, from - 1))) end
        out:insert(wrap(n))
        if to < #str(t) then out:insert(pandoc.Str(str(t):sub(to + 1))) end
      else out:insert(t) end
    end
    return out
  end
  local plain = {Cite = function(cite) return numbered(cite, pandoc.Str) end, Code = in_code, CodeBlock = in_code}

  local seen = {}  -- the programs already linked in this section
  local function linked(c)
    local here, label, place = chapters[c], chapters[c].label, places[c]
    local function link(content, id, part)
      if only and part and part ~= only and id ~= 'chapter-glossary' then return pandoc.Span(content, pandoc.Attr('', {'place'})) end
      return pandoc.Link(content, '#' .. id)
    end
    local function source(n)
      if tonumber(n) > place.sources then errors[#errors + 1] = label .. ': no source [' .. n .. ']' end
      return link(n, label .. '-source-' .. n)
    end
    -- "[3]", "[1," and "4]" in a word become links
    local open = false
    local function cited(word)
      local out, rest = pandoc.Inlines{}, word
      local function text(s) if s ~= '' then out:insert(pandoc.Str(s)) end end
      while rest ~= '' do
        local before, n, after, tail
        if open then
          before, n, after, tail = rest:match('^()(%d+)([%],])(.*)$')
          before = before and ''
        end
        if not n then
          open = false
          before, n, after, tail = rest:match('^(.-%[)(%d+)([%],])(.*)$')
          if after == ',' and tail ~= '' then n = nil end
        end
        if not n then text(rest); break end
        if after == ']' and before:sub(-1) == '[' then
          text(before:sub(1, -2)); out:insert(link('[' .. n .. ']', label .. '-source-' .. n))
          source(n)
        else
          text(before); out:insert(source(n)); text(after)
        end
        open, rest = after == ',', tail
      end
      return out
    end
    local function inlines(list)
      local out, all = pandoc.Inlines{}, str(list)
      open = false
      -- The word before the last space, for "chapter 12" as one link
      local function word() return #out > 1 and out[#out].t == 'Space' and out[#out - 1].t == 'Str' and out[#out - 1].text or '' end
      local function with_word(n, id, part, pattern)
        local before, name = word():match('^(.-)(%a+)$')
        if before and before:match('^[%(%[]?$') and pattern[name:lower()] then
          local space = out:remove(#out)
          out:remove(#out)
          if before ~= '' then out:insert(pandoc.Str(before)) end
          out:insert(link(pandoc.Inlines{pandoc.Str(name), space, pandoc.Str(n)}, id, part))
        else out:insert(link(n, id, part)) end
      end
      local letters = false  -- after "part A", as in "part A and B"
      for _, el in ipairs(list) do
        if el.t == 'Cite' then
          local name = el.citations[1].id
          for _, piece in ipairs(numbered(el, function(n) return pandoc.Span(n, pandoc.Attr('', {'number'})) end)) do
            if piece.t == 'Span' and piece.classes[1] == 'number' then
              if ids[name] then
                with_word(str(piece), ids[name], part_of[name],
                          {chapter = true, section = true, figure = true, kapitel = true, abschnitt = true, abbildung = true})
              end
            else out:insert(piece) end
          end
        elseif el.t == 'Code' then
          local folder = chapters_by_label[el.text] and word():match('^%(?folder$') and
                         (all:find('repository', 1, true) or all:find('examples', 1, true))
          out:insert(folder and pandoc.Link(el, PROGRAMS .. 'tree/main/' .. el.text) or el)
        elseif el.t == 'Str' then
          local before = word():lower():match('^%(?(%a+)$')
          local is_part = before == 'part' or before == 'parts' or before == 'teil'
          local roman, tail = el.text:match('^([IV]+)(%p*.*)$')
          local letter, rest = el.text:match('^([A-H])(%f[%W].*)$')
          if is_part and roman and ROMAN[roman] and parts[ROMAN[roman]] and not tail:match('^%w') then
            with_word(roman, 'part-' .. ROMAN[roman], ROMAN[roman], {part = true, teil = true})
            if tail ~= '' then out:insert(pandoc.Str(tail)) end
          elseif letter and place.parts[letter] and (is_part or letters) then
            letters = true
            with_word(letter, place.parts[letter], nil, {part = true, teil = true})
            if rest ~= '' then out:insert(pandoc.Str(rest)) end
          else
            if el.text ~= 'and' and el.text ~= 'or' and el.text ~= 'to' then letters = false end
            out:extend(cited(el.text))
          end
        else out:insert(el) end
      end
      return out
    end
    return {
      traverse = 'topdown',
      Inlines = inlines,
      Header = function(h) return h:walk(plain), false end,
      Image = function(i) return i:walk(plain), false end,
      Link = function(l)
        l = l:walk(plain)
        local id = l.target:match('^#(.+)$')
        if not id then return l, false end
        local chapter = id:match('^chapter%-(.+)$')
        if places[c].headings[id] then l.target = '#' .. places[c].headings[id]
        elseif chapter and ids[chapter] == id then
          if only and part_of[chapter] ~= only and chapter ~= 'glossary' then return pandoc.Span(l.content), false end
        elseif not (id:match('^part%-%d$') or id:match('%-source%-%d+$') or id:match('^term%-') or id:match('%-part%-%l$')
                    or id:match('^figure%-') or numbers[id]) then
          errors[#errors + 1] = label .. ': no heading for the link #' .. id
        end
        return l, false
      end,
      -- Done already, and looking again would never end
      Span = function(s) if s.classes:includes('place') then return s, false end end,
      Strong = function(s)
        -- "C:" in front of a check belongs to part C of the exercise, and a term leads to the glossary
        local text = str(s)
        local letter = text:match('^([A-H]):$')
        if letter and place.parts[letter] then return pandoc.Strong{link(text, place.parts[letter])}, false end
        local id = label ~= 'glossary' and (terms[text] or terms[text:lower()] or terms[text:gsub('s$', '')])
        if id then return pandoc.Strong{pandoc.Link(s.content, '#' .. id)}, false end
      end,
      Code = function(code)
        code = in_code(code)
        if label ~= 'glossary' and not seen[code.text] and is_program(label, code.text) then
          seen[code.text] = true
          return pandoc.Link(code, program_url(label, code.text)), false
        end
        return code
      end,
      CodeBlock = function(b)
        b = in_code(b)
        if b.attributes.file then b.attributes.href = program_url(label, b.attributes.file) end
        return b
      end,
    }
  end

  -- "loop, map. Short explanations are in the glossary": each term leads to its entry
  local function link_terms(p, stop, label)
    local out, term, at = pandoc.Inlines{}, pandoc.Inlines{}, nil
    for i, el in ipairs(p.content) do
      if el.t == 'Str' and el.text == stop then at = i; break end
      local text, mark = nil, nil
      if el.t == 'Str' then text, mark = el.text:match('^(.*)([,.])$') end
      if mark and (mark == ',' or p.content[i + 2] and str(p.content[i + 2]) == stop) then
        term:insert(pandoc.Str(text))
        local id = terms[str(term)]
        if not id then errors[#errors + 1] = label .. ': not in the glossary: ' .. str(term) end
        out:extend{pandoc.Link(term, '#' .. (id or '')), pandoc.Str(mark)}
        term = pandoc.Inlines{}
      elseif #term == 0 and (el.t == 'Space' or el.t == 'SoftBreak') then out:insert(el)
      else term:insert(el) end
    end
    for i = at or #p.content + 1, #p.content do out:insert(p.content[i]) end
    return pandoc.Para(out)
  end

  local blocks, stop, in_sources = pandoc.Blocks{}, nil, false
  for i, b in ipairs(doc.blocks) do
    local c = chapter_of[i]
    if b.t == 'Header' then
      if b.level <= 2 then seen = {} end
      stop, in_sources = NEW_TERMS[str(b)], SOURCES[str(b)]
    elseif stop and b.t == 'Para' then
      b, stop = link_terms(b, stop, chapters[c].label), nil
    end
    blocks[i] = pandoc.Blocks{b}:walk(in_sources and plain or linked(c))[1]
  end
  if #errors > 0 then error('\n' .. table.concat(errors, '\n')) end

  -- Add the part headings, and keep only the wanted part
  local out, part, last = pandoc.Blocks{}, nil, nil
  local glossary, text, bold = pandoc.Blocks{}, {}, {}
  for i, b in ipairs(blocks) do
    local n = chapter_of[i]
    local wanted = not only or chapters[n].part == only
    if only and chapters[n].label == 'glossary' then
      glossary:insert(b)
      wanted = false
    elseif only and wanted then
      -- Paragraph by paragraph: str() of a whole table joins its cells without a space.
      local function add(el) text[#text + 1] = str(el) end
      pandoc.Blocks{b}:walk{Header = add, Para = add, Plain = add, CodeBlock = add,
                            Strong = function(s) bold[str(s)] = true end}
    end
    if wanted and chapters[n].part ~= part then
      part = chapters[n].part
      if latex then
        local title = parts[part]:gsub('^.-: ', '')
        out:insert(pandoc.RawBlock('latex', ('\\setcounter{part}{%d}\\part{%s}\\label{part-%d}'):format(part - 1, title, part)))
      else
        out:insert(pandoc.Header(1, parts[part], pandoc.Attr('part-' .. part, {'part'})))
      end
    end
    if wanted then
      if latex and n ~= last then
        out:insert(pandoc.RawBlock('latex', ('\\setcounter{chapter}{%d}'):format(n - 1)))
      end
      out:insert(b)
      if n ~= last and untranslated(n) then out:insert(pandoc.Para{pandoc.Emph(words.untranslated)}) end
      last = n
    end
  end
  if only then
    text = table.concat(text, ' '):gsub('\u{201E}', ' '):gsub('\u{201C}', ' '):gsub('\u{201D}', ' ')
    out:extend(part_glossary(glossary, text, bold, chapters, parts, only))
    doc.meta.subtitle = parts[only]
  end
  doc.blocks = out
  return doc
end

-- 1. Collapsible answers: only HTML supports them, elsewhere <summary> becomes a bold line.
-- 2. The italic line "Figure: ..." or "Abbildung: ..." becomes the caption of the figure.
local function blocks(bs)
  local out, wait = pandoc.Blocks{}, false
  for _, b in ipairs(bs) do
    local prev = out[#out]
    if not html and b.t == 'RawBlock' and b.format:match('html') then
      local t = b.text:match('<summary>(.-)</summary>')
      if t then out:insert(pandoc.Para{pandoc.Strong{pandoc.Str(t)}})
      elseif b.text:match('<summary>') then wait = true end  -- pandoc splits <summary>Text</summary>
    elseif wait and (b.t == 'Plain' or b.t == 'Para') then
      out:insert(pandoc.Para{pandoc.Strong(b.content)}); wait = false
    elseif caption(b, prev) then
      out[#out] = pandoc.Figure(prev.content, {long = {pandoc.Plain(b.content[1].content)}}, prev.attr)
    elseif latex and b.t == 'Table' and prev and prev.t == 'Header' then
      -- Keep a heading with the table below it
      out:insert(#out, pandoc.RawBlock('latex', '\\needspace{16\\baselineskip}'))
      out:insert(b)
    else
      out:insert(b)
    end
  end
  return out
end

-- Images are at most as wide as the text.
-- "content/../images" becomes "images": with ".." in the path, pandoc leaves the PNG copies
-- out of the .docx, and older versions of Word show no picture.
local function image(i)
  i.src = i.src:gsub('[^/]+/%.%./', '')
  if not html and not i.attributes.width then i.attributes.width = '100%' end
  return i
end

-- Marks at the side say where something belongs: the language and the file of a program, or the
-- operating systems of a command. The Markdown file names them:
--   ```python {file=aimee.py}     ```console {os="Linux, macOS"}     ```console {os=all}
-- A paragraph that starts with "**Windows:**" gets the mark too, without the colon.
local LANGUAGES = {python = 'Python', go = 'Go', rust = 'Rust', c = 'C', sql = 'SQL', fortran = 'Fortran', cobol = 'COBOL', basic = 'BASIC', javascript = 'JavaScript',
                   haskell = 'Haskell', racket = 'Racket', smalltalk = 'Smalltalk', elixir = 'Elixir', kotlin = 'Kotlin', prolog = 'Prolog', html = 'HTML',
                   css = 'CSS', make = 'Make', yaml = 'YAML', toml = 'TOML', json = 'JSON', ini = 'INI', dafny = 'Dafny', tla = 'TLA+', lean = 'Lean', dockerfile = 'Containerfile'}
local SYSTEMS = {Linux = true, macOS = true, Windows = true}

-- The text of the mark and its color; nil if a name is not a system
local function systems(text)
  if text == 'all' then return words.all_systems, 'all' end
  local count = 0
  for name in text:gmatch('[^,]+') do
    if not SYSTEMS[name:match('^%s*(.-)%s*$')] then return nil end
    count = count + 1
  end
  if count > 0 then return text, count == 1 and text:lower() or 'some' end
end

-- The mark itself: a name on a colored ground, and below it the file. LaTeX and HTML take the color
-- from pdf.tex and book.css, Word and LibreOffice from here.
local COLORS = {program = '334155', all = '2F6B3A', some = '8A5A00', linux = '8A5A00', macos = '64748B', windows = '1D4E89'}
local function mark(name, file, kind, before_code, url)
  -- The margin has room for about 20 characters, so a long name goes on after a folder or a word
  local files = {}
  if file and #file > 20 then
    local first, second = file:match('^(.*/)(.+)$')
    if not first then first, second = file:match('^(.*_)(.+)$') end
    files = first and {first, second} or {file}
  elseif file then
    files = {file}
  end
  if latex then
    return pandoc.RawBlock('latex', ('\\sidemark{%s}{%s}{%s}{%s}'):format(
      kind, before_code and '11pt' or '-1pt', name, table.concat(pandoc.List(files):map(function(text)
        text = text:gsub('_', '\\_')
        return url and ('\\href{%s}{%s}'):format(url, text) or text
      end), '\\\\')))
  elseif odt then
    local function line(style, text) return '<text:p text:style-name="' .. style .. '">' .. text .. '</text:p>' end
    return pandoc.RawBlock('opendocument', '<text:p text:style-name="Side_20_Mark_20_Anchor"><draw:frame ' ..
      'draw:style-name="Side_20_Mark_20_Frame" text:anchor-type="paragraph" svg:width="0.95in" svg:x="-1in" svg:y="0.03in">' ..
      '<draw:text-box fo:min-height="0.1in">' .. line('Side_20_Mark_20_' .. kind, name) ..
      table.concat(pandoc.List(files):map(function(text) return line('Side_20_Mark', url and '<text:a xlink:type="simple" xlink:href="' .. url .. '">' .. text .. '</text:a>' or text) end)) .. '</draw:text-box></draw:frame></text:p>')
  elseif docx then
    local function line(text, color, ground)
      local link = url and not ground
      local function field(what) return link and '<w:r>' .. what .. '</w:r>' or '' end
      return '<w:p><w:pPr><w:pStyle w:val="SideMark"/><w:framePr w:w="1200" w:hSpace="120" w:wrap="around" ' ..
        'w:vAnchor="text" w:hAnchor="page" w:x="150" w:y="' .. (before_code and 30 or 130) .. '"/></w:pPr>' ..
        field('<w:fldChar w:fldCharType="begin"/>') .. field('<w:instrText xml:space="preserve"> HYPERLINK "' .. (url or '') .. '" </w:instrText>') ..
        field('<w:fldChar w:fldCharType="separate"/>') .. '<w:r><w:rPr><w:color w:val="' .. color .. '"/>' ..
        (ground and '<w:shd w:val="clear" w:color="auto" w:fill="' .. ground .. '"/>' or '') ..
        '</w:rPr><w:t xml:space="preserve"> ' .. text .. ' </w:t></w:r>' .. field('<w:fldChar w:fldCharType="end"/>') .. '</w:p>'
    end
    return pandoc.RawBlock('openxml', line(name, 'FFFFFF', COLORS[kind]) ..
      table.concat(pandoc.List(files):map(function(text) return line(text, COLORS[kind]) end)))
  end
  local text = pandoc.Inlines{pandoc.Strong{pandoc.Str(name)}}
  for _, part in ipairs(files) do text:extend{pandoc.LineBreak(), url and pandoc.Link(part, url) or pandoc.Str(part)} end
  return pandoc.Div({pandoc.Para(text)}, pandoc.Attr('', {'mark'}))
end

local function side(block, kind, name, file, url)
  local m = mark(name, file, kind, block.t == 'CodeBlock', url)
  if html then return pandoc.Div({m, block}, pandoc.Attr('', {'side', kind})) end
  return {m, block}
end

local function code(b)
  local os, file, url = b.attributes.os, b.attributes.file, b.attributes.href
  b.attributes.os, b.attributes.file, b.attributes.href = nil, nil, nil
  if os then
    local name, kind = systems(os)
    if not name then error('\nunknown system in {os="' .. os .. '"}') end
    return side(b, kind, name)
  elseif LANGUAGES[b.classes[1]] then
    return side(b, 'program', LANGUAGES[b.classes[1]], file, url)
  end
end

local function paragraph(p)
  local first = p.content[1]
  local name, kind = systems(first and first.t == 'Strong' and str(first):match('^(.+):$') or '')
  if not name then return nil end
  p.content:remove(1)
  if p.content[1] and p.content[1].t == 'Space' then p.content:remove(1) end
  return side(p, kind, name)
end

-- LaTeX draws a table without lines between the rows. This puts a border around every cell.
local function grid(t)
  local n = #t.colspecs
  local s = pandoc.write(pandoc.Pandoc{t}, 'latex')
  s = s:gsub('\\begin{longtable}(%b[]){@{}(.-)@{}}\n', function(position, columns)
    columns = columns:gsub('\n%s*>', '|>'):gsub('^|?', '|'):gsub('%s*$', '|')
    if not columns:find('>') then columns = '|' .. columns:gsub('|', ''):gsub('%a', '%0|') end
    return '\\begin{longtable}' .. position .. '{' .. columns .. '}\n'
  end, 1)
  s = s:gsub('\\linewidth %- %d+\\tabcolsep', ('\\linewidth - %d\\tabcolsep - %d\\arrayrulewidth'):format(2 * n, n + 1))
  s = s:gsub('\\toprule\\noalign{}\n', '\\hline\\rowcolor{tablehead}\n')
  s = s:gsub('\\midrule\\noalign{}\n', ''):gsub('\\bottomrule\\noalign{}\n', '')
  s = s:gsub(' \\\\\n', ' \\\\ \\hline\n')
  return pandoc.RawBlock('latex', s)
end

-- Column widths follow the content: the longest word always fits, the rest is shared out.
local LINE = 84
local function tab(t)
  if html then return nil end
  local n, word, len = #t.colspecs, {}, {}
  for c = 1, n do word[c], len[c] = 3, 3 end
  local function scan(rows)
    for _, r in ipairs(rows) do
      for c, cell in ipairs(r.cells) do
        local s = str(cell.contents)
        len[c] = math.max(len[c], utf8.len(s) or #s)
        for w in s:gmatch('%S+') do word[c] = math.max(word[c], utf8.len(w) or #w) end
      end
    end
  end
  scan(t.head.rows)
  for _, b in ipairs(t.bodies) do scan(b.body) end
  local need, base = 0, 0
  for c = 1, n do need = need + len[c] + 2; base = base + word[c] + 2 end
  local w, sum = {}, 0
  if need <= LINE then
    for c = 1, n do w[c] = len[c] + 2 end
    sum = LINE
  else
    local rest, extra = math.max(0, LINE - base), 0
    for c = 1, n do extra = extra + math.min(len[c], 90) - math.min(word[c], 90) end
    for c = 1, n do
      w[c] = word[c] + 2 + (extra > 0 and rest * (math.min(len[c], 90) - word[c]) / extra or 0)
      sum = sum + w[c]
    end
  end
  for c = 1, n do t.colspecs[c] = {t.colspecs[c][1], w[c] / sum} end
  if latex then
    local size = n >= 6 and '\\scriptsize' or '\\small'
    -- A short table stays on one page
    local rows = #t.head.rows
    for _, body in ipairs(t.bodies) do rows = rows + #body.body end
    local room = rows <= 8 and ('\\needspace{%d\\baselineskip}'):format(2 * rows) or ''
    return {pandoc.RawBlock('latex', room .. '{' .. size), grid(t), pandoc.RawBlock('latex', '}')}
  end
  return t
end

-- In print, a long path in a sentence may break after a slash, but not after a leading one or after http://
local function breakable(b)
  return b:walk{Code = function(c)
    if #c.text < 20 or not c.text:find('/.') then return nil end
    local pieces = pandoc.Inlines{}
    local root = c.text:match('^%a+://') or c.text:match('^/*')
    local rest = c.text:sub(#root + 1)
    for piece in rest:gmatch('[^/]*/*') do
      if piece ~= '' then
        if #pieces > 0 then pieces:insert(pandoc.RawInline('latex', '\\allowbreak{}')) end
        pieces:insert(pandoc.Code(root .. piece, c.attr))
        root = ''
      end
    end
    return pieces
  end}
end

return {{Pandoc = number}, {Blocks = blocks}, {Image = image, Table = tab, CodeBlock = code, Para = paragraph},
        latex and {Para = breakable, Plain = breakable} or {}}
