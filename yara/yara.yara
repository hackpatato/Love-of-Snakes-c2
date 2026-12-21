rule Python_Malware_Generic {
    meta:
        description = "love of snakes c2 yara rules"
        author = "github/hackpatato"
        date = "2026-12-21"
        severity = "high"

    strings:
        $j1 = "\"data1\"" ascii wide
        $j2 = "\"data2\"" ascii wide
        $j3 = "\"data3\"" ascii wide
        $j4 = "'data1'" ascii
        $j5 = "'data2'" ascii
        $j6 = "'data3'" ascii

        $v1 = "Parameterz" ascii wide
        $v2 = "commandz" ascii wide
        $p1 = "persistence.bat" ascii wide
        $p2 = "Startup" ascii wide

        $k1 = "Python0loves0Fsnake" ascii wide
        $k2 = "implant.pyw" ascii wide
        $k3 = "persistence.bat" ascii wide

    condition:
        filesize < 1MB and
        (
            ($k1 and 2 of ($j*)) or
            ($k1 and 2 of ($v*)) or
            ($k3 and $k2) or
            (2 of ($j*) and 2 of ($v*)) or
            (2 of ($v*) and $p2 and $k3)
        )
}