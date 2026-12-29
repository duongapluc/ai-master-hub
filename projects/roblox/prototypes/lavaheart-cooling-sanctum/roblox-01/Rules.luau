-- Server only. The presentation snapshot contains pressure values, not the answer.
local Rules = {}
local layouts = {
    { symbols = {"◇", "○", "△"}, meters = {"NORMAL", "HIGH", "NORMAL"}, clue = "△" },
    { symbols = {"△", "◇", "○"}, meters = {"HIGH", "NORMAL", "NORMAL"}, clue = "○" },
    { symbols = {"○", "△", "◇"}, meters = {"NORMAL", "NORMAL", "HIGH"}, clue = "○" },
}
function Rules.layout(index)
    return layouts[(index - 1) % #layouts + 1]
end
function Rules.valveOK(layout, channel, scanned, holding)
    return scanned and holding and layout.meters[channel] == "NORMAL" and layout.symbols[channel] == layout.clue
end
function Rules.canCP2(bridgeLocked, phaseHere, anchorHere, phaseAlive, anchorAlive, sameAttempt)
    return bridgeLocked and phaseHere and anchorHere and phaseAlive and anchorAlive and sameAttempt
end
return Rules
