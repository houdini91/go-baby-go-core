FeatureScript 3112;
import(path : "onshape/std/common.fs", version : "3112.0");
ChairPS::import(path : "ea4d3727f798579d2adb1f0e", version : "435cac4830bc76bb104fc2d2");   // l58: SCRATCH lane39 PS (fs47i wing) as frozen in r5c-x version df62daf2 (09:05 UTC); element mv read from that version

// ===================================================================================================================
// l53 (kit-only Part Studio "Side pads – Kit r5c"): the chair + both wings come from the already-built SCRATCH lane39 PS (fs47i wing),
// instantiated from its cached build (like a Derived feature: the UI picker hung on this workspace, and the REST derive JSON was refused).
// The kit feature (gbgSidePadX) follows in the same Part Studio, so findWing / armRestCheck see the same bodies at the same placement.
// Only FS-kit (this file = gbg_sidepad_r5c.fs + this tail, with the ChairPS import after the header) carries it; FS1 does not.
// ===================================================================================================================
const CHAIR_PARTS = ["left_arm_rest", "base", "left_wing", "top_back", "mid_back", "right_arm_rest", "right_wing"];   // the 7 chair parts of SCRATCH lane39 PS (names; their count is checked)
const CHAIR_KIT_FID = "FwBY1a6kBSCoXQn_2";   // l53: the kit feature (gbgSidePadX) of SCRATCH lane39 PS: its bodies are NOT imported (getProperty is refused during a regen, so parts are picked by creating feature, not by name)
annotation { "Feature Type Name" : "GbG chair import (wing source: SCRATCH lane39 PS)" }
export const gbgChairImport = defineFeature(function(context is Context, id is Id, definition is map)
    precondition { annotation { "Name" : "Keep all bodies (debug)" } definition.keepAll is boolean; }
    {
        // method 1: instantiator (as std Derived); method 2 (named, reported): build() + opMergeContexts. Both errors are kept in gbgImpErr.
        var how = "instantiate";  var err = "";
        var q = qNothing();
        try
        {
            const inst = newInstantiator(id + "i");
            q = addInstance(inst, { "buildFunction" : ChairPS::build, "partQuery" : qSubtraction(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), qCreatedBy(makeId(CHAIR_KIT_FID), EntityType.BODY)), "configuration" : {} } as PartStudioData, { "name" : "c" });
            instantiate(context, inst);
        }
        catch (e1)
        {
            err = "instantiate: " ~ toString(e1);
            how = "build+merge";
            try
            {
                const before = evaluateQuery(context, qEverything(EntityType.BODY));
                const ctx = ChairPS::build();
                opMergeContexts(context, id + "m", { "contextFrom" : ctx });
                q = qSubtraction(qBodyType(qEverything(EntityType.BODY), BodyType.SOLID), qUnion(before));
            }
            catch (e2) { err = err ~ " | build+merge: " ~ toString(e2);  setVariable(context, "gbgImpErr", err);  throw regenError("chair import failed: " ~ err); }
        }
        setVariable(context, "gbgImpErr", how ~ (err == "" ? "" : " (after " ~ err ~ ")"));
        const got = evaluateQuery(context, qBodyType(q, BodyType.SOLID));
        if (size(got) != size(CHAIR_PARTS)) throw regenError("chair import (" ~ how ~ "): " ~ size(got) ~ " solids, want the " ~ size(CHAIR_PARTS) ~ " chair parts " ~ toString(CHAIR_PARTS));
        const kept = got;  const del = [];
        reportFeatureInfo(context, id, "chair import (" ~ how ~ "): " ~ size(kept) ~ " chair parts, " ~ size(del) ~ " other bodies dropped");
    }, { "keepAll" : false });
