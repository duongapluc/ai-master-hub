-- Scenario checks run on Studio's test server before the two-client test.
local Rules = require(script.Parent.Rules)
for index = 1, 3 do
    local layout = Rules.layout(index)
    local good = 0
    for channel = 1, 3 do
        if Rules.valveOK(layout, channel, true, true) then good += 1 end
        assert(not Rules.valveOK(layout, channel, false, true), "requires scan")
        assert(not Rules.valveOK(layout, channel, true, false), "requires Phase at coolant lever")
    end
    assert(good == 1, "exactly one normal matching valve per layout")
end
assert(not Rules.valveOK(Rules.layout(1), 4, true, true))
assert(not Rules.canCP2(false, true, true, true, true, true), "bridge locked")
assert(not Rules.canCP2(true, true, false, true, true, true), "Phase alone")
assert(not Rules.canCP2(true, false, true, true, true, true), "Anchor alone or Phase departed")
assert(not Rules.canCP2(true, true, true, true, false, true), "dead member")
assert(not Rules.canCP2(true, true, true, true, true, false), "stale attempt")
assert(Rules.canCP2(true, true, true, true, true, true), "pair on both pads")
return "PASS 3 layouts, valve gates, CP2 presence, health and attempt"
