annotation { "Feature Type Name" : "GbG stub test" }
export const gbgStubTest = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Case" } isInteger(definition.caseN, { (unitless) : [-1, -1, 99] } as IntegerBoundSpec); }
    {
        const fx = function(t) { return (SKIN_X - Q(0, t, 0)[0]) / dirD()[0]; };
        const NOSE_DD = (KIT_XMAX - SKIN_X) / dirD()[0];
        for (var zs in [1, -1])
        {
            const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
            const r0 = { "t" : -42.4, "cs" : rectCorners(nose[0] - NOSE_DD, fx(-42.4) + 3.0, nose[1], nose[2], nose[3]) };
            const r1s = { "t" : -41.0, "cs" : rectCorners(3.0 - NOSE_DD, fx(-41.0) + 3.0, 224.0, 258.0, 3.0) };
            const b1 = { "t" : -37.0, "cs" : colBlend(0.45) };  const b2 = { "t" : -35.0, "cs" : colBlend(0.8) };
            const h = function(t) { return { "t" : t, "cs" : colHold() }; };
            const o = { "t" : -13.0, "cs" : COL_OUT };
            const vars = [["full", [r0, r1s, b1, b2, h(-33.0), h(-28.0), h(-23.0), h(-18.0), o]],
                          ["no-nose", [b1, b2, h(-33.0), h(-28.0), h(-23.0), h(-18.0), o]],
                          ["2-hold", [r0, r1s, b1, b2, h(-33.0), h(-18.0), o]],
                          ["no-blend", [r0, r1s, h(-33.0), h(-28.0), h(-23.0), h(-18.0), o]],
                          ["hold-only", [h(-33.0), h(-18.0), o]],
                          ["nose+1blend", [r0, r1s, b1, h(-33.0), h(-18.0), o]],
                          ["nose-b2", [r0, r1s, b2, h(-33.0), h(-18.0), o]]];
            var out = "zs " ~ zs ~ ":";
            for (var i = 0; i < size(vars); i += 1)
            {
                var res = "ok";
                try { colLoft(context, id + ("v" ~ (zs > 0 ? "L" : "H") ~ i), vars[i][1]); } catch (e) { res = "FAIL"; }
                out = out ~ " " ~ vars[i][0] ~ "=" ~ res;
            }
            println(out);
        }
    }, { "caseN" : -1 });
