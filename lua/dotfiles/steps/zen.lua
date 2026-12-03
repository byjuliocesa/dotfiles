local u = require("dotfiles.util")

local ZEN_DIR = u.config_home .. "/zen"
local SHORTCUTS = u.root .. "/config/zen/zen-keyboard-shortcuts.json"
local EXTENSIONS = u.root .. "/config/zen/extensions.txt"

-- O perfil padrão é o que a seção [Install...] do profiles.ini aponta.
local function profile_dir()
  local ini = ZEN_DIR .. "/profiles.ini"
  if not u.exists(ini) then
    return nil
  end
  local section, path
  for line in io.lines(ini) do
    local header = line:match("^%[(.+)%]$")
    if header then
      section = header
    else
      local value = section and section:match("^Install") and line:match("^Default=(.+)$")
      if value then
        path = value
      end
    end
  end
  return path and (ZEN_DIR .. "/" .. path) or nil
end

-- Zen reescreve os próprios atalhos ao fechar; copiar com ele aberto perderia a cópia.
local function zen_running()
  return u.check({ "pgrep", "-x", "zen-bin" }) or u.check({ "pgrep", "-x", "zen" })
end

local function installed_ids(profile)
  local ids = {}
  local path = profile .. "/extensions.json"
  if not u.exists(path) then
    return ids
  end
  for _, addon in ipairs(vim.json.decode(u.read(path)).addons or {}) do
    ids[addon.id] = true
  end
  return ids
end

local function extension_pairs()
  local pairs_ = {}
  for line in io.lines(EXTENSIONS) do
    local id, url = line:match("^(%S+)%s+(%S+)")
    if id and not vim.startswith(id, "#") then
      table.insert(pairs_, { id = id, url = url })
    end
  end
  return pairs_
end

return {
  run = function()
    local profile = profile_dir()
    if not profile or not u.is_dir(profile) then
      u.warn("Skipping Zen because no default profile was found in " .. ZEN_DIR)
      return
    end

    if zen_running() then
      u.warn("Zen is open: close it and run install again to copy the keyboard shortcuts")
    else
      local dst = profile .. "/zen-keyboard-shortcuts.json"
      if not u.same_file(SHORTCUTS, dst) then
        if u.exists(dst) then
          u.backup(dst)
        end
        u.copy(SHORTCUTS, dst)
        u.log("Copied Zen keyboard shortcuts")
      end
    end

    -- Extensões não se instalam por arquivo sem mexer no perfil; só avisa o que falta.
    local have = installed_ids(profile)
    for _, ext in ipairs(extension_pairs()) do
      if not have[ext.id] then
        u.warn("Zen extension missing: install " .. ext.url)
      end
    end
  end,
}
