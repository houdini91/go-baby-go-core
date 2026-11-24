# included by l13/patch_fs.py (exec): step 4 carrier set. checkSet CAR_L / CAR_R builds only the 4 carriers of one side + pins.
rep('''    annotation { "Name" : "Right, D0 + D1 (80 settings)" } R01, annotation { "Name" : "Right, D2 + D3 (80 settings)" } R23 }''',
    '''    annotation { "Name" : "Right, D0 + D1 (80 settings)" } R01, annotation { "Name" : "Right, D2 + D3 (80 settings)" } R23,
    annotation { "Name" : "Carrier set, left: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_L,
    annotation { "Name" : "Carrier set, right: the 4 carriers S/L x LO/HI + carbon pins (builds only those)" } CAR_R }''')
rep('''// F8: every setting of one side''', '''// lane 13: the carrier set of one side: AR-{L|R}-{S,L}-{LO,HI}-r5c, each with its carbon pins (named with the carrier code);
// everything else the carrier build makes is deleted. The same plug + collar + button pod on all of them.
function buildCarrierSetX(context is Context, id is Id, s is number, carbon is boolean, engr is boolean) returns string
{
    var out = "";
    for (var drop in DROPS) for (var zs in [1, -1])
    {
        const code = "AR-" ~ sideL(s) ~ "-" ~ armCode(drop) ~ "-" ~ flipCode(zs);
        const sid = id + ("cs" ~ armCode(drop) ~ flipCode(zs));
        stage(context, "carrier set " ~ code);
        var src = findWing(context, s);
        if (s < 0) { src = copyOf(context, sid + "wm", src); opTransform(context, sid + "wmx", { "bodies" : src, "transform" : mirX() }); }
        const car = buildCarrierX(context, sid + "car", src, drop, zs, carbon);
        if (s < 0) opDeleteBodies(context, sid + "dwm", { "entities" : src });
        opDeleteBodies(context, sid + "dx", { "entities" : qUnion(concatenateArrays([[car.button, car.sleeve, car.rod, car.arm, car.ctch, car.nose], car.springs, car.screws, car.nuts, car.caps])) });
        const keep = concatenateArrays([[car.carrier], car.carbon]);
        if (s < 0) opTransform(context, sid + "mir", { "bodies" : qUnion(keep), "transform" : mirX() });
        if (engr)
        {
            const m = s < 0 ? -1 : 1;  const o = QS(XD[0], -12.0, 236.0);  const xd = dirT();  const n = -dirD();
            engrave(context, sid + "e", car.carrier, vector(m * o[0], o[1], o[2]), vector(m * xd[0], xd[1], xd[2]), vector(m * n[0], n[1], n[2]), code ~ " r5c", 3.0, 0.4);
        }
        name(context, car.carrier, "GBG-SP-" ~ code ~ "-r5c carrier");
        paint(context, car.carrier, color(0.70, 0.76, 0.84));
        for (var i = 0; i < size(car.carbon); i += 1) name(context, car.carbon[i], "GBG-SP-CF2-r5c carbon pin Ø2 x " ~ PIN_L ~ " (" ~ code ~ ")");
        if (size(car.carbon) > 0) paint(context, qUnion(car.carbon), color(0.15, 0.16, 0.17));
        var cs = "";  try silent { cs = getVariable(context, "gbgCarrier"); }
        out = out ~ code ~ ": " ~ cs ~ ". ";
    }
    return out;
}
// F8: every setting of one side''')
rep('''        if (definition.checkSet != XCheck.OFF)''', '''        if (definition.checkSet == XCheck.CAR_L || definition.checkSet == XCheck.CAR_R)
        {
            var rep = "";
            try { rep = buildCarrierSetX(context, id + "set", definition.checkSet == XCheck.CAR_L ? 1 : -1, definition.carbon, definition.engrave); }
            catch (e)
            {
                const em = "Carrier set failed at " ~ stageOf(context) ~ ": " ~ toString(e);
                setVariable(context, "gbgKitErr", em);
                reportFeatureWarning(context, id, em);
                return;
            }
            var msg = "";  try silent { msg = getVariable(context, "gbgSkipped"); }
            if (msg != "") reportFeatureWarning(context, id, "CARRIER SET: " ~ msg ~ " |INFO| " ~ rep);
            else reportFeatureInfo(context, id, "CARRIER SET: " ~ rep);
            return;
        }
        if (definition.checkSet != XCheck.OFF)''')
