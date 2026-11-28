// lane 47 stub C: pinHoles (#5 concentric rims, 2-pass common R) on a stand-in wing (vertical cylinder R60 whose face passes the pin rays
// ~ x 161.5, like the bulged parent face); prints gbgPins / gbgPinRim / skipped, solids, volume removed
annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        setVariable(context, "gbgSkipped", "");
        var r = "";
        try
        {
            fCylinder(context, id + "w", { "bottomCenter" : v3(101.5, 111.0, 190.0), "topCenter" : v3(101.5, 111.0, 300.0), "radius" : 60.0 * millimeter });
            const w = qCreatedBy(id + "w", EntityType.BODY);
            const v0 = evVolume(context, { "entities" : w }) / millimeter ^ 3;
            pinHoles(context, id + "ph", w, 1);
            var pins = "";  var rim = "";  try silent { pins = getVariable(context, "gbgPins");  rim = getVariable(context, "gbgPinRim"); }
            r = "solids " ~ size(evaluateQuery(context, qAllModifiableSolidBodies())) ~ " removed " ~ r1(v0 - evVolume(context, { "entities" : w }) / millimeter ^ 3) ~ " mm3 | " ~ rim ~ " | " ~ pins;
        }
        catch (e) { r = "THROW " ~ toString(e); }
        var skipped = "";  try silent { skipped = getVariable(context, "gbgSkipped"); }
        println("L47C -> " ~ r ~ " | skipped [" ~ skipped ~ "]");
    }, { "caseN" : -1 });
