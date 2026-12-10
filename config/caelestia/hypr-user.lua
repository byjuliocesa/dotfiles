-- Monitores Dell S2421HN: HDMI à esquerda, DVI à direita
hl.monitor({
    output   = "HDMI-A-1",
    mode     = "preferred",
    position = "0x0",
    scale    = 1,
})

hl.monitor({
    output   = "DVI-D-1",
    mode     = "preferred",
    position = "1920x0",
    scale    = 1,
})

-- Layout de cada teclado: o comando `keyboard` escolhe e grava em keyboards.lua.
-- intl é o americano com tecla morta: ' + c = ç, ~ + a = ã; ' + espaço sai o próprio '.
local perfis = {
    br   = { kb_layout = "br", kb_variant = "abnt2" },
    us   = { kb_layout = "us", kb_variant = "" },
    intl = { kb_layout = "us", kb_variant = "intl" },
}
-- dofile e não require: require guarda o módulo e o reload não leria a escolha nova.
local ok_teclados, teclados = pcall(dofile, os.getenv("HOME") .. "/.config/caelestia/keyboards.lua")
if not ok_teclados then
    teclados = { padrao = "br", dispositivos = {} }
end

hl.config({ input = perfis[teclados.padrao] or perfis.br })

for name, perfil in pairs(teclados.dispositivos or {}) do
    local p = perfis[perfil]
    if p then
        hl.device({ name = name, kb_layout = p.kb_layout, kb_variant = p.kb_variant })
    end
end

-- SUPER + ALT + K passa o teclado em uso para o próximo layout (br → us → intl).
hl.bind("SUPER + ALT + K", hl.dsp.exec_cmd(os.getenv("HOME") .. "/.local/bin/keyboard proximo"))

-- SUPER + Ctrl direito abre o menu de contexto no elemento focado (Shift+F10).
-- Espera soltar as teclas: com SUPER ainda pressionado, o app receberia SUPER + Shift + F10.
-- Ao soltar o Ctrl direito o Hyprland ainda o conta como modificador; só "SUPER + Control_R" nunca casava.
hl.bind("SUPER + CTRL + Control_R", hl.dsp.exec_cmd("sleep 0.25 && ydotool key 42:1 68:1 68:0 42:0"), { release = true })

-- Serviços desta máquina que não vão para o repo: ~/.config/caelestia/hypr-local.lua,
-- que devolve { on_start = function() ... end }.
local has_local, machine = pcall(require, "hypr-local")

hl.on("hyprland.start", function()
    if has_local and type(machine) == "table" and machine.on_start then
        machine.on_start()
    end
    -- Terminal com tmux; ao subir, o tmux restaura as sessões salvas.
    -- Sem o fish no meio, ninguém manda as cores do tema ao foot e o fundo fica o escuro padrão.
    hl.exec_cmd("foot -e sh -c 'cat ~/.local/state/caelestia/sequences.txt 2>/dev/null; tmux attach-session 2>/dev/null || exec tmux'")
end)

-- Plugin dynamic-cursors (build manual em ~/.local/src/hypr-dynamic-cursors)
hl.plugin.load(os.getenv("HOME") .. "/.local/lib/hyprland-plugins/dynamic-cursors.so")

if hl.plugin.dynamic_cursors then
    hl.config({ plugin = { dynamic_cursors = {
        enabled = true,
        mode    = "tilt",
        tilt = {
            limit      = 5000,
            activation = "negative_quadratic",
            full       = 60,
        },
        shake = {
            enabled   = true,
            threshold = 6.0,
            base      = 4.0,
            speed     = 4.0,
            timeout   = 2000,
        },
    }}})
end

-- Layout gerado pelo nwg-displays
pcall(require, "monitors")
