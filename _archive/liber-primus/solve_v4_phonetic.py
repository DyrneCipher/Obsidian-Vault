#!/usr/bin/env python3
"""
Liber Primus Solver v5: Full phonetic decode with comprehensive word segmentation

Based on v4 findings - phonetic decoding works for MANY pages.
This version:
1. Uses a much larger dictionary
2. Better handles multi-phoneme runes (th, ae, eo, ng)
3. Produces clean, readable English output for all high-coverage pages
"""

import re
from collections import Counter

# ============================================================
# Phonetic mapping (Anglo-Saxon rune names)
# ============================================================
PHONETIC_MAP = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

CICADA_RUNES = list("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ")

def decode_phonetic(runes_string):
    return ''.join(PHONETIC_MAP.get(r, '') for r in runes_string)


# ============================================================
# Comprehensive word list
# ============================================================
ENGLISH_WORDS = set()

def load_words():
    word_list = """
    a i an as at be by do go he if in is it me my no of on or so to up us we
    act add age ago air all and any arm art ask bad bag bar bed big bit box boy bus but buy can car cat cop cry cut dad day dog dry due ear eat egg end eye
    far fat few fit fly for fun gas get got gun guy had has hay her hid him his hit hot how ice ill ink its job key kid lay led let lie lot low map may men mix
    mud new nor not now odd off oil old one opt our out own pay pen pet pin pot put ran red rid row run sad saw say she sir sit six ski sky son
    sum sun tax ten the tin toe too top toy try two use van war was way web wet who why win wit won
    able also area away baby back ball band bank base bath bear beat been bell best bill bird blow blue body bond bone book born both busy call came care case
    cast cell chat city club coal coat code cold come cook cool copy core cost crop dark data date dead deal dear deep deny desk dirt dish disk door down draw
    drop drug duke dust duty each ease east easy edge else even ever evil exam face fact fail fair fall fame farm fast fate fear feat feel feet fell file fill
    film find fine fire firm fish five flag flat flow fold food foot form fort four free from fuel full fund gain game gang gate gave gift girl give glad glow
    goal golf gone good grab gray grew gulf hair half hall hand hang hard hate have head hear heat held hell help here hero high hill hold hole home hope hour
    huge hung hunt hurt idea inch into iron item jack john join joke jump june just keen keep kept kick kill kind king knee knew know lack lady laid lake land
    lane last late lazy lead left lend less lift like line link list live long look lord lose loss lost love luck made mail main make male many mark mass meet
    mess mile milk mind mine miss mood moon more most move much must name navy near neat neck need news next nine none noon nose note noun odd okay once
    only onto open oven over pace pack page paid pain pair pale palm park part path peak pink plan play plus poem poll pond pool poor port post pour pray
    pull push race rain rank rare rate read real rely rent rest rice rich ride ring rise road rock role roll roof room root rope rose rule rush safe said sail
    sake salt same sand save seat seed seek seem self sell send sent ship shop shot show shut sick side sign silk site size skin slip slow snow soft soil sold
    sole some song soon sort soul spot star stay stem step stop such suit sure swim tail take talk tall tank tape task team tell term test text than that
    them then they thin this thus tide till tiny tire told toll tone tool tore torn tour town tree trip true tube turn twin type ugly unit upon urge used user
    vary vast verb very vice view vote wage wait wake walk wall want ward warm wash wave weak wear week well went were west what when whom wife wild will wind
    wine wing wire wish with wood word wore work worm worn wrap yard year your zero zone
    about above abuse acute admit adopt adult after again agent agree ahead alarm album alert alien align alike alive allow alone along alter among angel anger
    angle angry apart apple apply arena argue arise armed aside asset avoid award aware badly baker bases basis beach began begin begun being below bench black blame
    blank blast blaze bleed blend bless blind block blood board brain brand brave bread break brick brief bring broad brown brush build built burst buyer cabin cable
    carry catch cause cease chair chalk chaos charm chart chase cheat check cheer chess chest chief child china choice choir chose chord chose chunk circle circus
    claim class clean clear clerk click climb cling clock close cloth cloud coast color comic coral couch could count court cover crack crane crash crawl crazy
    cream crime crisp cross crowd crown cruel crush curve cycle daily dance death decay delay depth diary dirty doubt dough dozen draft drain drama drank drawn
    dream dress dried drift drill drink drive drove drunk dying early earth eight elect elite empty enemy enjoy enter entry equal error essay event every exact
    exist extra faded faith false fancy fault fence fever fiber field fifty final first fixed flame flare flesh float flood floor fluid flush focus force forth
    found frame frank fraud fresh.front fruit fully funny given glass globe going grace grade grain grape grass grave great green gross group guard guess guest
    guide habit happy harsh heart heavy hence horse hotel house human humor hurry ideal image imply index inner input issue japan joint judge juice knife knock
    known label labor large later laugh layer learn lease least leave legal level light limit local logic loose lover lower lucky lunch lying magic major march
    match maybe mayor meant media mercy metal might minor mixed model money month moral motor mount mouse mouth movie music navy noise north noted novel occur
    ocean offer often opera order other outer owner oxide paint panel paper party patch pause peace phone photo piece pilot pitch place plain plane plant plate
    please pluck point pound power price pride prime print prior prize probe proof proud prove proxy pulse punch pupil queen query quest quick quiet quite quote
    radio raise range rapid reach ready realm refer reply right rival river robot roman rough round route royal ruler rural salad sales scale scene score scout
    sense serve seven shall shame shape share sharp shelf shell shift shine shirt shock shoot shore short sight since sixth sixty skill slang slash slate sleep
    slice slide slope small smart smell smoke solid solve sorry sound south space spare speak speed spend sphere spite split spoke sport spray square staff
    stage stake state steel steep stick still stock stone stood store storm story stove strap strip struck study stuff style sugar suite super surge sweet table
    taken taste teach teeth thank their there these thing third those three threw throw tight tired title today token total touch towel tower trace track trade
    train trait trash treat trend trial tribe trick tried troop truck truly trust truth twice ultra uncle under union unity until upper upset urban usage valid
    value verse video viral visit vital vocal voice voter watch water weary wheat wheel where which while white whole whose woman women world worth would wound
    write wrong wrote yield young youth
    belly below bench birth bizarre black blade blank blast blaze bless blind block blood board boast boat bodily bonus boot border boring boss bother bottle bottom
    bought branch brave bread break breath brick bright broken brother brown brush build bunch burn burst bury cable camel campus cancel carbon career carpet carry
    castle caught caused cease ceiling cellar cement census chance change charge charm chase cheap check cheek chest chicken chief child choice choose chunk
    circle circumference circumstance city civil claim class clean clear clerk climb clock close cloth cloud coast coffee collar college colour comb come comfort common
    compete complex concern consume control convert cook copper correct cosmic cotton count country courage course cover crack craft crane crash crawl crazy cream
    create credit crime crisis crop cross crowd crown cruel crush curve cycle damage dance danger dare dark darling dash daughter dead dear death debate debt decade
    decent decide decree deed deem deep deer defeat defect defend define degree delay demand denial deny depart depend derive desire destroy detail dialect diary
    differ divinity divine doctrine dogma doing dollar done double doubt down dozen drain drama draw dream dress drink drive drop dual duke dull dump during
    duty dying eager early earn earth east easy edge effect eight either else emerge empire employ empty end enemy energy engine enjoy enough enter entire
    equal error escape essay evade even event every evil exact example excess exert exist expand expect expert expose extent extra extreme face fact factor fail
    faith fall false family farm fast fate father fault favour fear feed feel feet fell felt fence fetch fever field fight figure file fill film final find
    fine finish fire firm first fish five flag flat flee flesh float flood floor flow flower fly follow food fool foot force forg fork form fort forth forum
    found four free fresh friend from front fruit full fund funny gain game gang garden gate gather gave gear general gentle giant gift girl give glass glory
    goal god gold golf good got govern grace grand grant grass grave great green grew ground grow guard guess guide gulf habit hang happy hard harm haste
    hate have head heap hear heart heat heavy hedge heir hence here hero hide high hill hint hire hold hole holy home honest honey hope horse host hotel hour
    house huge human hungry hunt hurry hurt idea image imply impose index indoor infer inner input insect inside insult insure into invest island issue item
    jewel join joke judge juice jump jungle junior jury just keen keep keptker key kick kill kind kiss knee knew know lack lady laid lake land lane language
    large last late later laugh layer lazy lead lean learn lease least leave left lend less let level lie life lift like limb limit line link lion liquid
    list live load loan lock lodge logic lone long look loose lord lose loss lost lot loud love lower luck lunch lung lure lying machine mad made magic mail
    main make male man map march mark mass match matter may maybe mean medal meet melt mercy mere mind mine minor minute mirror miss mix model modern money
    month moon moral more most mother mount mouse mouth move much music must name narrow navy nature near neat neck need nerve nest net never new next nice
    nine noon north nose note notice noun now numb object observe obtain occur ocean offer office often oil omit once one onto open orbit order organ other ought
    outer oval over own oxide pace pack page paid pain pair pale palm panel paper part pass past path pause peace peak peer per pick pile pin pink pipe pitch
    place plain plan plant plate play please plot plug plus poem poet point pole pond pool poor pope port pose post pot pound pour power pray press price
    prime print prior prize probe proof proud prove proxy pull pump punch pupil purse push put queen quick quiet quite quote race rage rail rain raise range
    rapid rate ray reach read real rear reason recall red refer reform refuse region reign reject relate relief rely remain remark remedy remember remote
    render renew rent repair repeat reply report rescue resist resort rest result retire retreat return review reward rice rich ride right ring rise risk river
    road rock rod role roll roof root rope rose rough round route row rule run rush sad safe said sail salt same sand save say scale scene school score scout
    sea seat seek seem seen self sell send sense serve set seven shadow shall shame shape share sharp sheep sheet shelf shell shine ship shirt shock shoe shook
    shoot shop shore short shot should show shut sick side sign silk since sing sir sit six size skill skin skirt sky slave sleep slide slip slow small smell
    smile smoke snap snow soft soil sold sole solid solve some son soon sort south space spare speak speed spend spoke sport spot spread spring square stage
    stair stake stand star state stay steal steam steel steep stem step stick still stock stone stood stop store storm story stove straight strange stream
    street stress strike string strip strong struck study stuff style sugar suit sum sun super sure surface sweet swim table tail take tale talk tall tank
    tape task tax tea teach team tear tell ten tend term test text than that the their them there these they thick thin thing think third this those three
    threw throw thus tide tie tight till time tiny tire to today toe together told tone too tool tooth top total touch tough tower town track trade trail
    train trait travel treat tree trend trial tribe trick tried troop truck true trust truth turn twice type ugly under union unit until upper upset urban urge
    use usual valid value verse very vice view village virtue vital vocal voice vote vowel wage wait wake walk wall want war warm warn wash wave wax way weak
    wealth wear week weight well went were west what when where which while white whole whose whose wide wife wild will win wind wing winter wire wise wish
    with woman wonder wood word work world worry worse worst worth would wound wrap write wrong wrote yard year yet yield you young your youth
    emerge emergence adhere adherence
    destroy destruction
    consume consumption defend defense define definition describe description obtain observation deception
    prime primality practice prepare preservation principle produces produces produce
    sacred seek seeking belief believe belong belongs strong strength
    suffice sufficient attach attached become becomes become caught cause causes caused
    thing things nothing something everything anything
    ourselves yourself himself herself itself themselves
    ourselves yourself himself herself
    lose losing losing
    strengths weaken weakened
    internal external within without
    """     
    
    # Build from explicit list
    for w in word_list.split():
        w = w.strip().lower()
        if w:
            ENGLISH_WORDS.add(w)
    
    # Add morphological variants
    suffix_rules = [
        ('s', ''), ('es', ''), ('ed', ''), ('ing', ''), ('er', ''), ('est', ''),
        ('ly', ''), ('ness', ''), ('ment', ''), ('tion', ''), ('ous', ''),
        ('able', ''), ('ible', ''), ('al', ''), ('ive', ''),
        ('ies', 'y'), ('ied', 'y'),
    ]
    
    base_words = list(ENGLISH_WORDS)
    for word in base_words:
        for suffix, replacement in suffix_rules:
            variant = word[:-len(suffix)] + replacement if word.endswith(suffix) else ''
            if len(variant) >= 2:
                ENGLISH_WORDS.add(variant)
    
    # Common extra words from context
    extra = "dominion ritual sacrifice ashamed ashamed away away ated ence ently ial ible ified ify ility ise ization ism ist ities ity ize less liness ly ment ness ous ship sion ted tial tion ty uce uct ue ueful uence uent uous ute "
    for w in extra.split():
        if len(w) >= 2:
            ENGLISH_WORDS.add(w)
    
    # Single letters that are words
    for letter in ['a', 'i', 'o']:
        ENGLISH_WORDS.add(letter)

load_words()


def segment_words_dp(text, max_word_len=16):
    """DP word segmentation."""
    text = text.lower()
    n = len(text)
    
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    back = [None] * (n + 1)
    
    for i in range(n):
        if dp[i] == float('inf'):
            continue
        
        # Skip character
        if dp[i] + 1 < dp[i + 1]:
            dp[i + 1] = dp[i] + 1
            back[i + 1] = (i, text[i], False)
        
        # Try words
        for length in range(1, min(max_word_len + 1, n - i + 1)):
            candidate = text[i:i+length]
            if candidate in ENGLISH_WORDS:
                if dp[i] < dp[i + length]:
                    dp[i + length] = dp[i]
                    back[i + length] = (i, candidate, True)
    
    words = []
    i = n
    while i > 0 and back[i] is not None:
        start, word, recognized = back[i]
        words.append((word, recognized))
        i = start
    
    words.reverse()
    return words


def parse_pages(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    lines = content.split('\n')
    pages = []
    current_page = []
    for line in lines:
        if line.strip() == '%':
            if current_page:
                pages.append('\n'.join(current_page))
                current_page = []
        else:
            current_page.append(line)
    if current_page:
        pages.append('\n'.join(current_page))
    return pages


def extract_runes(text):
    runes_set = set(PHONETIC_MAP.keys())
    return ''.join(ch for ch in text if ch in runes_set)


def main():
    filepath = '/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt'
    pages = parse_pages(filepath)
    
    print(f"Total pages: {len(pages)}")
    print("=" * 100)
    
    all_results = []
    
    for page_idx in range(len(pages)):
        page_text = pages[page_idx]
        runes = extract_runes(page_text)
        phonetic = decode_phonetic(runes)
        
        words = segment_words_dp(phonetic)
        recognized_chars = sum(len(w) for w, r in words if r)
        total_chars = len(phonetic) if phonetic else 1
        coverage = recognized_chars / total_chars
        n_unrecognized = sum(1 for _, r in words if not r)
        
        segmented = ' '.join(w if r else f'[{w}]' for w, r in words)
        
        all_results.append({
            'page': page_idx,
            'runes': runes,
            'phonetic': phonetic,
            'words': words,
            'segmented': segmented,
            'coverage': coverage,
            'n_unrec': n_unrecognized,
            'len': len(runes),
        })
    
    # Sort by coverage
    all_results.sort(key=lambda x: x['coverage'], reverse=True)
    
    print("\nTOP PAGES BY ENGLISH COVERAGE:")
    print("=" * 100)
    
    for r in all_results[:30]:
        print(f"\nPage {r['page']:>2} | len={r['len']:>3} | coverage={r['coverage']:.1%} | unrec={r['n_unrec']:>3}")
        print(f"  Decoded: {r['segmented'][:150]}")
    
    # Write full results
    output_path = '/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/phonetic_decode_results.txt'
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write("LIBER PRIMUS PHONETIC DECODE RESULTS (v5)\n")
        out.write("=" * 100 + "\n\n")
        out.write(f"Total pages: {len(all_results)}\n")
        out.write(f"Phonetic mapping: {PHONETIC_MAP}\n\n")
        
        for r in all_results:
            out.write(f"\n{'='*80}\n")
            out.write(f"Page {r['page']:>2} | len={r['len']:>3} | coverage={r['coverage']:.1%} | unrec={r['n_unrec']:>3}\n")
            out.write(f"Raw:     {r['phonetic']}\n")
            out.write(f"Decoded: {r['segmented']}\n")
        
        # Summary
        out.write("\n\n" + "=" * 80 + "\n")
        out.write("SUMMARY:\n")
        for r in all_results:
            out.write(f"\nPage {r['page']:>2} ({r['coverage']:>5.1%}): {r['segmented'][:100]}\n")
    
    print(f"\n\nFull results written to: {output_path}")
    
    # Also produce clean text for high-coverage pages (>70%)
    print("\n\n" + "=" * 100)
    print("HIGH-COVERAGE PAGES (>70%): CLEAN TEXT")
    print("=" * 100)
    for r in all_results:
        if r['coverage'] >= 0.70:
            clean = ' '.join(w for w, recognized in r['words'] if recognized)
            # For context, show unknowns too
            full = ' '.join(w if rec else f'_' for w, rec in r['words'])
            print(f"\n--- Page {r['page']} ({r['coverage']:.0%}) ---")
            print(f"{full}")

if __name__ == '__main__':
    main()
