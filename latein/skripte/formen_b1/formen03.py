"""Vorschlag zu 1845. python -I formen03.py QUELLE.json erkenne_form.py [NEUE_DATEI.json]"""
import hashlib
import json
import runpy
import sys
import tempfile
from pathlib import Path

SHA = '5395f167509159bce9db7abb33209760de36c2d8aa8a66b9cd77df1669a5615a'


def vorschlag(daten):
    basis = daten['formen']
    if hashlib.sha256(json.dumps(basis, sort_keys=True, ensure_ascii=True).encode()).hexdigest() != SHA:
        raise ValueError('Formenstand weicht von 100a95b ab. Neu prüfen.')
    neu, gesperrt = [], []
    for f in basis:
        lemma, ziel = f['lemma_id'], f['bestimmung']
        basisinfo = dict(herkunft='Vorschlag 1845', status='ungeprüft, keine Benotung')
        if (lemma, ziel) == ('L-gladius', 'Vok. Sg.'):
            gesperrt.append(dict(f, grund='Vokativ nicht als Aufgabe stellen, auch keine Ersatzform'))
            continue
        if lemma == 'L-dea' and ziel in ('Dat. Pl.', 'Abl. Pl.'):
            neu.append(dict(f, **basisinfo, form='deābus', segmentiert='de-ābus',
                            verwendung='soll', hinweis='Schulische Zielform nach 1845, Druck offen'))
            neu.append(dict(f, **basisinfo, verwendung='auch_annehmen',
                            hinweis='Als Variante akzeptieren, nicht isoliert abfragen'))
            continue
        neu.append(f)
        if lemma == 'L-locus' and ziel in ('Nom. Pl.', 'Akk. Pl.'):
            muster = next(e for e in basis if e['lemma_id'] == 'L-negotium' and e['bestimmung'] == ziel)
            neu.append(dict(f, **basisinfo, form='loca', segmentiert='loc-a',
                            bestimmung_struktur=dict(f['bestimmung_struktur'], genus='n'),
                            ab_schritt=muster['ab_schritt'], ab_lektion=muster['ab_lektion'],
                            verwendung='kontext', kontext='Orte',
                            hinweis='Neutrum Plural bei räumlichen Orten. Ohne Kontext nicht benoten.'))
    return dict(daten, formen=neu, gesperrt=gesperrt, freigabe=False,
                beschreibung='P-FORMEN-03 · Vorschlag aus 100a95b, nicht für automatische Benotung',
                erzeugt_mit='formen03.py', tests='Keine Freigabe. Alte Testergebnisse beziehen sich auf die Quelle.')


def pruefe(d, reader):
    if not __debug__:
        raise RuntimeError('Tests erfordern aktivierte Assertions')
    assert len(d['formen']) == 2118 and len(d['gesperrt']) == 1
    with tempfile.TemporaryDirectory() as tmp:
        datei = Path(tmp) / 'probe.json'
        datei.write_text(json.dumps(d), encoding='utf8')
        index = reader['laden'](datei)
    def treffer(wort, lemma, bis=12):
        return {x['bestimmung'] for x in reader['erkenne'](wort, bis, index) if x['lemma_id'] == lemma}
    for wort in ('deābus', 'deabus', 'deīs', 'deis'):
        assert not treffer(wort, 'L-dea', 5)
        assert treffer(wort, 'L-dea', 6) == {'Dat. Pl.'}
        assert treffer(wort, 'L-dea', 8) == {'Dat. Pl.', 'Abl. Pl.'}
    assert not treffer('dēabus', 'L-dea')
    assert not treffer('gladī', 'L-gladius')
    assert not treffer('gladie', 'L-gladius')
    assert not any(e['lemma_id']=='L-gladius' and e['bestimmung']=='Vok. Sg.' for e in d['formen'])
    assert not treffer('loca', 'L-locus', 5)
    assert treffer('loca', 'L-locus', 6) == {'Nom. Pl.', 'Akk. Pl.'}
    assert treffer('locī', 'L-locus') == {'Nom. Pl.', 'Gen. Sg.'}
    assert treffer('locōs', 'L-locus') == {'Akk. Pl.'}
    assert not treffer('locā', 'L-locus')
    for e in d['formen']:
        if e['form']=='loca':
            assert e['kontext']=='Orte' and e['bestimmung_struktur']['genus']=='n'
        if e['lemma_id']=='L-dea' and e['bestimmung'] in ('Dat. Pl.', 'Abl. Pl.'):
            assert e['verwendung']==('soll' if e['form']=='deābus' else 'auch_annehmen')


if __name__ == '__main__':
    quelle, suche, *ausgabe = sys.argv[1:]
    if len(ausgabe)>1:
        raise SystemExit(__doc__)
    d = vorschlag(json.loads(Path(quelle).read_text(encoding='utf8')))
    pruefe(d, runpy.run_path(suche))
    if ausgabe:
        with Path(ausgabe[0]).open('x', encoding='utf8') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    print('OK · 2115 Ausgangszeilen, 1 gesperrt, 4 hinzugefügt, 2118 im Testindex')
