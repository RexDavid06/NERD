import zipfile
from lxml import etree as ET

source = 'Final_Project_Ecopy.docx'
target = 'Final_Project_Ecopy_partial_corrections.docx'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

with zipfile.ZipFile(source) as original:
    data = {item.filename: original.read(item.filename) for item in original.infolist()}
    infos = original.infolist()

root = ET.fromstring(data['word/document.xml'])
paragraphs = root.findall('.//' + W + 'p')
changes = {
    500: 'A solar panel consists of an assembly of solar cells. Ideally, a solar cell can be modeled by a current source in parallel with a diode. However, since no solar cell can be practically ideal, a shunt resistance Rsh and a series resistance Rs components are added to the model. The resulting equivalent circuit of a solar cell is shown in Figure 3.1.',
    501: '', 502: '', 503: '', 504: '',
    505: 'The equation which describes the current- voltage characteristics of the cell is given as',
    507: 'q: charge on an electron', 508: 'n: diode quality factor',
    509: 'T: working temperature of cell     VL: load voltage',
    510: 'I₀: saturation current of diode     I: current through Rs',
    511: 'IL: load current.',
    515: '3.3.5 Waste Collector/Trash Can', 516: '',
    517: 'Thermoplastic material is used in fabricating the trash can or waste collector. This is due to its availability, light weight, easy of moulding and resistance to corrosion.',
    518: '3.3.6 Power Supply and Battery',
    519: 'The power supply consists of a 12V, 50Watts solar panel, a 20A charge controller and a 12V, 18Ah, lead acid battery. The power supply circuit is shown in figure 3.3.',
    520: '', 521: '', 522: '', 523: '', 524: '', 525: '', 526: '',
    530: '3.4 Fabrication Procedure',
    531: 'The machine frame is fabricated from 38.1mm mild steel pipe of 1.5mm. In the fabrication of the machine frame, several instruments were used such as an arc welding machine, a hack saw, and angle grinder, a vice, square and measuring tape. The arc welding machine was set at 145A. In fabricating the frame, two lengths of 1016mm are measured using a measuring tape and cut using a hacksaw with one end of the pipes chamfered. One length of 584.2mm is measured and cut with both ends chamfered. Following the same procedure, two lengths of 508mm are cut with chamfers on both ends to match that of the previously cut pieces.',
    532: '',
    533: 'These cut pieces are arranged and tack welded. A square rule and plum are used in order to ensure straightness of the pipes. After checking and certifying their proper alignment, the tacked frame is then welded using an arc welding machine and filler rod. An angle grinder is used in grinding of excess welds at the welded joints.',
    534: '',
    535: 'Bearings are housed in bearing sittings which are fabricated from ¾ inch square pipes. Four bearing sittings are fabricated. The bearing sittings are then welded in place to the machine frame.',
    536: '',
    537: 'The shafts are cut to a length of 609.6mm and fitted in place on the bearings. Sprockets are welded to the top shaft and the chain attached with the bottom shaft serving as an idler. The chains are linked with a wire mesh to from the conveyor.',
    538: '', 539: '',
}
for index, replacement in changes.items():
    nodes = paragraphs[index].findall('.//' + W + 't')
    if not nodes:
        raise ValueError(f'Paragraph {index} has no text')
    nodes[0].text = replacement
    for node in nodes[1:]:
        node.text = ''

data['word/document.xml'] = ET.tostring(root, encoding='utf-8', xml_declaration=True)
with zipfile.ZipFile(target, 'w') as output:
    for info in infos:
        output.writestr(info, data[info.filename])
with zipfile.ZipFile(target) as result:
    assert result.testzip() is None
print(target)
