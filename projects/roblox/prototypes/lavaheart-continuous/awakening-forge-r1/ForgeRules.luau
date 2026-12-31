local Forge = {
    rockPeriod = 3,
    rockStart = Vector3.new(-26, 27.65, 214),
    rockEdge = Vector3.new(-26, 10.48, 162),
    rockRun = 2.18, rockEnd = 2.78, rockRadius = 2.04,
    ventPeriod = 5, ventOpen = 1.65, ventClose = 4.55, phaseWindow = 3.25,
}
function Forge.rockAt(beat: number, lavaY: number): (Vector3, number)
    local angle = 27.4 * beat / Forge.rockRadius
    if beat <= Forge.rockRun then
        return Forge.rockStart:Lerp(Forge.rockEdge, math.clamp(beat / Forge.rockRun, 0, 1)), angle
    end
    local t = math.clamp((beat - Forge.rockRun) / (Forge.rockEnd - Forge.rockRun), 0, 1)
    return Vector3.new(-26, Forge.rockEdge.Y + (lavaY - Forge.rockEdge.Y) * t * t, 162 - 13 * t), angle
end
function Forge.ventIsOpen(beat: number): boolean
    return beat >= Forge.ventOpen and beat < Forge.ventClose
end
function Forge.distanceXZSegment(point: Vector3, a: Vector3, b: Vector3): number
    local delta = Vector2.new(b.X-a.X,b.Z-a.Z)
    local fromA = Vector2.new(point.X-a.X,point.Z-a.Z)
    local length = delta:Dot(delta)
    if length < .0001 then return fromA.Magnitude end
    return (fromA-delta*math.clamp(fromA:Dot(delta)/length,0,1)).Magnitude
end
return Forge
