# Validate a 389-byte visible-language dataset (2D00) and build the Ukrainian one from it.
# Layout (LanguageManager.parseLangs): byte 0 = count n, then n records of 5 ASCII bytes (xx_YY)
# plus one voice byte, then zeros, then a 2-byte field at 385..386 (ASCII, e.g. "03"; kept unchanged),
# then a big-endian CRC-16 (init FFFF, poly 1021) over bytes 0..386.
# No bitwise awk extensions required. Character classes are spelled out: old gawk in a
# UTF-8 locale treats ranges like [a-z] by collation order (then "EN" would pass as "en").
# Usage: awk -v mode=list|target -v data=HEX -v allowed=de_DE,en_GB,... -f dataset.awk < /dev/null
# list:   prints the language codes, one line, space separated.
# target: prints the dataset with ar_SA removed and uk_UA (voice byte 01) appended, new count and CRC.
# Any failure prints "ERROR: <reason>" and exits 1.
function crc_xor(a,b, r,p,x,y) {
    r=0; p=1
    while (a || b) {
        x=a%2; y=b%2; if (x!=y) r+=p
        a=int(a/2); b=int(b/2); p*=2
    }
    return r
}
function hexval(s, n,i,c) {
    n=0
    for(i=1;i<=length(s);i++) {
        c=index("0123456789ABCDEF",substr(s,i,1))-1
        if(c<0) return -1
        n=n*16+c
    }
    return n
}
function hex2(v) { return substr(HEXD, int(v/16)+1, 1) substr(HEXD, v%16+1, 1) }
function crc_of(s, crc,i,j) {
    crc=65535
    for(i=1;i<=length(s);i+=2) {
        crc=crc_xor(crc,hexval(substr(s,i,2))*256)
        for(j=0;j<8;j++) {
            if(crc>=32768) crc=crc_xor((crc*2)%65536,4129)
            else crc=(crc*2)%65536
        }
    }
    return hex2(int(crc/256)) hex2(crc%256)
}
function ascii(h, v) {
    v=hexval(h)
    if(v>=48 && v<=57) return substr("0123456789", v-47, 1)
    if(v>=65 && v<=90) return substr("ABCDEFGHIJKLMNOPQRSTUVWXYZ", v-64, 1)
    if(v>=97 && v<=122) return substr("abcdefghijklmnopqrstuvwxyz", v-96, 1)
    if(v==95) return "_"
    return "?"
}
function fail(msg) { print "ERROR: " msg; failed=1; exit 1 }
BEGIN {
    HEXD="0123456789ABCDEF"
    LIMIT=19
    s=toupper(data)
    if(length(s)!=778 || s ~ /[^0123456789ABCDEF]/) fail("2D00 must be 389 bytes of hex")
    if(crc_of(substr(s,1,774))!=substr(s,775,4)) fail("2D00 CRC is invalid")
    n=hexval(substr(s,1,2))
    if(n<1 || n>32) fail("2D00 language count " n " is out of range")
    na=split(allowed, al, ",")
    for(i=1;i<=na;i++) ok[al[i]]=1
    if(na<1) fail("no firmware language list")
    for(i=0;i<n;i++) {
        rec=substr(s, 3+i*12, 12)
        c=""
        for(j=1;j<=10;j+=2) c=c ascii(substr(rec,j,2))
        v=substr(rec,11,2)
        if(c !~ /^[abcdefghijklmnopqrstuvwxyz][abcdefghijklmnopqrstuvwxyz]_[ABCDEFGHIJKLMNOPQRSTUVWXYZ][ABCDEFGHIJKLMNOPQRSTUVWXYZ]$/) fail("record " i+1 " is not a language code")
        if(c=="uk_UA" && mode=="target") fail("uk_UA is already listed (not installed by this package)")
        if(c!="uk_UA" && !(c in ok)) fail("language " c " is not in this firmware")
        if(v !~ /^0[0123]$/) fail("language " c " has an unknown voice byte " v)
        if(c in seen) fail("language " c " is listed twice")
        seen[c]=1; code[i]=c; voice[i]=v; raw[i]=substr(rec,1,10)
        if(c_list!="") c_list=c_list " "
        c_list=c_list c
    }
    if(1+n*6>385) fail("2D00 language list is too long")
    rest=substr(s, 3+n*12, 770-(2+n*12))
    if(rest ~ /[^0]/) fail("2D00 has data after the language list")
    trailer=substr(s,771,4)
    if(!("en_GB" in seen)) fail("en_GB is missing (needed for the English voice)")
    if(mode=="list") { print c_list; exit 0 }
    if(mode!="target") fail("unknown mode")
    out=""; m=0
    for(i=0;i<n;i++) {
        if(code[i]=="ar_SA") continue
        out=out raw[i] voice[i]; m++
    }
    # uk_UA = 75 6B 5F 55 41; records are copied as raw hex, never re-encoded from text.
    out=out "756B5F5541" "01"; m++
    if(m>LIMIT) fail("the list would have " m " languages; at most " LIMIT " are verified")
    out=hex2(m) out
    # gawk 3.1.5 (on the unit) keeps a stale length() after concatenation: measure fresh copies only.
    out=sprintf("%s", out)
    k=770-length(out)
    for(i=0;i<k;i++) out=out "0"
    out=out trailer
    out=sprintf("%s", out)
    if(length(out)!=774) fail("internal error: target length " length(out))
    print out crc_of(out)
    exit 0
}
END { if(failed) exit 1 }
