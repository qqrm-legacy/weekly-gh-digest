# GLSL Studies

454 procedural graphics studies for GLSL ES 3.00 and WebGL2. The project’s GLSL source, documentation, and rendered previews are available under the [MIT License](LICENSE).

| Collection | Studies | Integration |
| --- | ---: | --- |
| [Sculpt](#sculpt-studies) | 28 | Function modules |
| [Materials](#material-studies) | 19 | Function modules |
| [Fur](#fur-studies) | 10 | Standalone fragment shaders |
| [Fibres](#fibre-rendering-and-relighting-studies) | 10 | Standalone fragment shaders |
| [Leaves](#leaf-studies) | 10 | Standalone fragment shaders |
| [Terrain](#procedural-terrain-studies) | 30 | Standalone fragment shaders |
| [Volumes](#volume-studies) | 40 | Participating media, transient transport and angular optics |
| [Interfaces](#interface-studies) | 10 | Scene modules with camera and caustic passes |
| [Mechanical parts](#mechanical-parts) | 11 | Standalone fragment shaders |
| [Construction, joinery and masonry](#construction-joinery-and-masonry) | 15 | Standalone fragment shaders |
| [Textiles](#textiles) | 15 | Standalone fragment shaders |
| [Wear, deposits and ageing](#wear-deposits-and-ageing) | 16 | Standalone fragment shaders |
| [Liquid behavior and water surfaces](#liquid-behavior-and-water-surfaces) | 15 | Standalone fragment shaders |
| [Snow and ice formations](#snow-and-ice-formations) | 11 | Standalone fragment shaders |
| [Plant structures](#plant-structures) | 15 | Standalone fragment shaders |
| [Animal surface structures](#animal-surface-structures) | 13 | Standalone fragment shaders |
| [Minerals and crystals](#minerals-and-crystals) | 14 | Standalone fragment shaders |
| [Paper, pigment, and print](#paper-pigment-and-print) | 11 | Standalone fragment shaders |
| [Optical components](#optical-components) | 11 | Standalone fragment shaders |
| [Local deformation](#local-deformation) | 10 | Standalone fragment shaders |
| [Biological skin and soft tissue](#biological-skin-and-soft-tissue) | 10 | Standalone fragment shaders |
| [Fired ceramics, glazes, and glass](#fired-ceramics-glazes-and-glass) | 10 | Standalone fragment shaders |
| [Food and culinary microstructures](#food-and-culinary-microstructures) | 10 | Standalone fragment shaders |
| [Granular media, powders, and soils](#granular-media-powders-and-soils) | 10 | Standalone fragment shaders |
| [Combustion, plasma, and thermal phenomena](#combustion-plasma-and-thermal-phenomena) | 10 | Standalone fragment shaders |
| [Metallurgy and industrial finishes](#metallurgy-and-industrial-finishes) | 10 | Standalone fragment shaders |
| [Foams, emulsions, and porous solids](#foams-emulsions-and-porous-solids) | 10 | Standalone fragment shaders |
| [Electronics, microfabrication, and displays](#electronics-microfabrication-and-displays) | 10 | Standalone fragment shaders |
| [Fungi, mosses, marine life, and biofilms](#fungi-mosses-marine-life-and-biofilms) | 10 | Standalone fragment shaders |
| [Urban paving and architectural finishes](#urban-paving-and-architectural-finishes) | 10 | Standalone fragment shaders |
| [Consistent-palette game VFX](#consistent-palette-game-vfx) | 10 | Standalone fragment shaders |
| [Stylized multi-color game VFX](#stylized-multi-color-game-vfx) | 10 | Standalone fragment shaders |
| [Realistic physically-based VFX](#realistic-physically-based-vfx) | 10 | Standalone fragment shaders |
| [Choreographed animated game VFX](#choreographed-animated-game-vfx) | 10 | Standalone fragment shaders |

## Running a study

**Standalone shaders.** Draw a full-screen triangle with a WebGL2 vertex shader and use the selected file as the fragment shader. Set `uResolution` to the drawing buffer width and height in pixels. The mechanical, construction, textile, wear, liquid, ice, plant, animal, mineral, print, optics, deformation, skin, ceramics, food, granular, thermal, metals, foams, electronics, fungi_marine, urban, vfx_palette, vfx_stylized, vfx_realistic and vfx_animated collections render a complete frame with this uniform alone. For studies with an optional `uTime`, supply elapsed seconds to animate the scene. In the new studies that declare `uOpen`, compare 0 and 1 to see the alternate state or view. See the shader header for study-specific controls. For a first render, choose a leaf or terrain with its default camera. Fibres need `uLightMask = 7` for all lights. Use the [fibre camera table](fibres/README.md#using-the-shaders), [fur controls](fur/FUR_REPORT.md), or [terrain guide](terrain/README.md) for collection-specific setup.

**Function modules.** Start with `#version 300 es` and high-precision float and int declarations. Append the collection’s `00_common.glsl`, then `00_fibre.glsl` for strand functions, then the numbered module. For sculpt 13 and 18, insert `12_facetnoise.glsl` before the selected module. Supply the fragment output and `main()`. For example, after appending sculpt’s common layer and `01_terrace.glsl`, this fragment entry point displays the terrace height field.

```glsl
uniform vec2 uResolution;
out vec4 fragColor;

void main() {
    vec2 uv = gl_FragCoord.xy / uResolution;
    Terrace surface = terrace(uv.y, uv, terraceSpec());
    fragColor = vec4(vec3(surface.h), 1.0);
}
```

The [curved engraving and enamel specimens](sculpt/TOOLS.md#cylinder-engraving-and-chipped-enamel) include a plate-to-cylinder comparison and coating cutaway. The [GLSL geometry check](common/checks/README.md) verifies dimensions, material IDs and wind transforms on the GPU.

## Compiler compatibility

Clay Strips exposes `ClayStripsSpec.length` by default. For glslang 16.6.0, define `CLAY_STRIPS_LENGTH_FIELD` as `stripLength` before assembling the module and use `s.stripLength` in that host.

## Adding a study

Keep existing IDs stable. Use `<collection>/lib/NN_name.glsl` and `previews/<collection>/NN_name.jpg` with the same stem. Add a gallery cell and update the counts above. Document dependencies or host controls in the shader header. Check that the gallery links open the matching shader and preview.

## Sculpt studies

| [Terraced terrain](sculpt/lib/01_terrace.glsl) | [Polished terrazzo](sculpt/lib/02_polish.glsl) | [Impact crater](sculpt/lib/03_crater.glsl) |
| :---: | :---: | :---: |
| [![Terraced terrain render](previews/sculpt/01_terrace.jpg)](sculpt/lib/01_terrace.glsl) | [![Polished terrazzo render](previews/sculpt/02_polish.jpg)](sculpt/lib/02_polish.glsl) | [![Impact crater render](previews/sculpt/03_crater.jpg)](sculpt/lib/03_crater.glsl) |
| **[Mud cracks](sculpt/lib/04_mudcrack.glsl)** | **[Hammered copper](sculpt/lib/05_hammered.glsl)** | **[Overlapping scales](sculpt/lib/06_scales.glsl)** |
| [![Mud cracks render](previews/sculpt/04_mudcrack.jpg)](sculpt/lib/04_mudcrack.glsl) | [![Hammered copper render](previews/sculpt/05_hammered.jpg)](sculpt/lib/05_hammered.glsl) | [![Overlapping scales render](previews/sculpt/06_scales.jpg)](sculpt/lib/06_scales.glsl) |
| **[Diamond knurling](sculpt/lib/07_knurl.glsl)** | **[Panel seams](sculpt/lib/08_panels.glsl)** | **[Layered stone](sculpt/lib/09_strata.glsl)** |
| [![Diamond knurling render](previews/sculpt/07_knurl.jpg)](sculpt/lib/07_knurl.glsl) | [![Panel seams render](previews/sculpt/08_panels.jpg)](sculpt/lib/08_panels.glsl) | [![Layered stone render](previews/sculpt/09_strata.jpg)](sculpt/lib/09_strata.glsl) |
| **[Woven denim](sculpt/lib/10_weave.glsl)** | **[Clay strips](sculpt/lib/11_claystrips.glsl)** | **[Faceted gold](sculpt/lib/12_facetnoise.glsl)** |
| [![Woven denim render](previews/sculpt/10_weave.jpg)](sculpt/lib/10_weave.glsl) | [![Clay strips render](previews/sculpt/11_claystrips.jpg)](sculpt/lib/11_claystrips.glsl) | [![Faceted gold render](previews/sculpt/12_facetnoise.jpg)](sculpt/lib/12_facetnoise.glsl) |
| **[Chiseled edges](sculpt/lib/13_chiseledge.glsl)** | **[Trimmed facets](sculpt/lib/14_trimfacet.glsl)** | **[Fracture](sculpt/lib/15_fracture.glsl)** |
| [![Chiseled edges render](previews/sculpt/13_chiseledge.jpg)](sculpt/lib/13_chiseledge.glsl) | [![Trimmed facets render](previews/sculpt/14_trimfacet.jpg)](sculpt/lib/14_trimfacet.glsl) | [![Fracture render](previews/sculpt/15_fracture.jpg)](sculpt/lib/15_fracture.glsl) |
| **[Engraved grooves](sculpt/lib/16_damgroove.glsl)** | **[Weld bead](sculpt/lib/17_weldbead.glsl)** | **[Peeling paint](sculpt/lib/18_peellayer.glsl)** |
| [![Engraved grooves render](previews/sculpt/16_damgroove.jpg)](sculpt/lib/16_damgroove.glsl) | [![Weld bead render](previews/sculpt/17_weldbead.jpg)](sculpt/lib/17_weldbead.glsl) | [![Peeling paint render](previews/sculpt/18_peellayer.jpg)](sculpt/lib/18_peellayer.glsl) |
| **[Gyroid infill](sculpt/lib/19_gyroidinfill.glsl)** | **[Gathered satin](sculpt/lib/20_wrinkle.glsl)** |  |
| [![Gyroid infill render](previews/sculpt/19_gyroidinfill.jpg)](sculpt/lib/19_gyroidinfill.glsl) | [![Gathered satin render](previews/sculpt/20_wrinkle.jpg)](sculpt/lib/20_wrinkle.glsl) |  |

## Material studies

| [Jay feather](materials/lib/01_feather.glsl) | [Silk brocade](materials/lib/02_brocade.glsl) | [Gelatin mould](materials/lib/04_jelly.glsl) |
| :---: | :---: | :---: |
| [![Jay feather render](previews/materials/01_feather.jpg)](materials/lib/01_feather.glsl) | [![Silk brocade render](previews/materials/02_brocade.jpg)](materials/lib/02_brocade.glsl) | [![Gelatin mould render](previews/materials/04_jelly.jpg)](materials/lib/04_jelly.glsl) |
| **[Ruby grapefruit](materials/lib/05_citrus.glsl)** | **[Soap film](materials/lib/06_thinfilm.glsl)** | **[Wood end grain](materials/lib/07_endgrain.glsl)** |
| [![Ruby grapefruit render](previews/materials/05_citrus.jpg)](materials/lib/05_citrus.glsl) | [![Soap film render](previews/materials/06_thinfilm.jpg)](materials/lib/06_thinfilm.glsl) | [![Wood end grain render](previews/materials/07_endgrain.jpg)](materials/lib/07_endgrain.glsl) |
| **[Ferrofluid](materials/lib/08_ferrofluid.glsl)** | **[Frost dendrite](materials/lib/09_frost.glsl)** | **[Opal](materials/lib/10_opal.glsl)** |
| [![Ferrofluid render](previews/materials/08_ferrofluid.jpg)](materials/lib/08_ferrofluid.glsl) | [![Frost dendrite render](previews/materials/09_frost.jpg)](materials/lib/09_frost.glsl) | [![Opal render](previews/materials/10_opal.jpg)](materials/lib/10_opal.glsl) |
| **[Paper honeycomb](materials/lib/11_honeycomb.glsl)** | **[Kelp ribbon](materials/lib/12_kelp.glsl)** | **[Staghorn coral](materials/lib/13_coral.glsl)** |
| [![Paper honeycomb render](previews/materials/11_honeycomb.jpg)](materials/lib/11_honeycomb.glsl) | [![Kelp ribbon render](previews/materials/12_kelp.jpg)](materials/lib/12_kelp.glsl) | [![Staghorn coral render](previews/materials/13_coral.jpg)](materials/lib/13_coral.glsl) |
| **[Candle wax](materials/lib/14_wax.glsl)** | **[Tooled leather](materials/lib/15_leather.glsl)** | **[Succulent rosette](materials/lib/16_rosette.glsl)** |
| [![Candle wax render](previews/materials/14_wax.jpg)](materials/lib/14_wax.glsl) | [![Tooled leather render](previews/materials/15_leather.jpg)](materials/lib/15_leather.glsl) | [![Succulent rosette render](previews/materials/16_rosette.jpg)](materials/lib/16_rosette.glsl) |
| **[Amber syrup coil](materials/lib/17_coiling.glsl)** | **[Dew on lotus](materials/lib/18_dew.glsl)** | **[Damascus steel](materials/lib/19_damascus.glsl)** |
| [![Amber syrup coil render](previews/materials/17_coiling.jpg)](materials/lib/17_coiling.glsl) | [![Dew on lotus render](previews/materials/18_dew.jpg)](materials/lib/18_dew.glsl) | [![Damascus steel render](previews/materials/19_damascus.jpg)](materials/lib/19_damascus.glsl) |
| **[Mushroom gills](materials/lib/20_gills.glsl)** |  |  |
| [![Mushroom gills render](previews/materials/20_gills.jpg)](materials/lib/20_gills.glsl) |  |  |

## Local sculpt tools

[Using sculpt tools 21–28](sculpt/TOOLS.md)

| [Selected-edge chamfer and fillet](sculpt/lib/21_edge_finish.glsl) | [Local planar scrape](sculpt/lib/22_local_scrape.glsl) | [Profiled engraving](sculpt/lib/23_profile_engrave.glsl) |
| :---: | :---: | :---: |
| [![Selected-edge chamfer and fillet render](previews/sculpt/21_edge_finish.jpg)](sculpt/lib/21_edge_finish.glsl) | [![Local planar scrape render](previews/sculpt/22_local_scrape.jpg)](sculpt/lib/22_local_scrape.glsl) | [![Profiled engraving render](previews/sculpt/23_profile_engrave.jpg)](sculpt/lib/23_profile_engrave.glsl) |
| **[Outline emboss and deboss](sculpt/lib/24_outline_stamp.glsl)** | **[Stepped pocket and rebate](sculpt/lib/25_stepped_pocket.glsl)** | **[Fitted inlay](sculpt/lib/26_fitted_inlay.glsl)** |
| [![Outline emboss and deboss render](previews/sculpt/24_outline_stamp.jpg)](sculpt/lib/24_outline_stamp.glsl) | [![Stepped pocket and rebate render](previews/sculpt/25_stepped_pocket.jpg)](sculpt/lib/25_stepped_pocket.glsl) | [![Fitted inlay render](previews/sculpt/26_fitted_inlay.jpg)](sculpt/lib/26_fitted_inlay.glsl) |
| **[Pinch and crease](sculpt/lib/27_pinch_crease.glsl)** | **[Directional scallop gouge](sculpt/lib/28_scallop_gouge.glsl)** |  |
| [![Pinch and crease render](previews/sculpt/27_pinch_crease.jpg)](sculpt/lib/27_pinch_crease.glsl) | [![Directional scallop gouge render](previews/sculpt/28_scallop_gouge.jpg)](sculpt/lib/28_scallop_gouge.glsl) |  |

## Fur studies

10 procedural animal-fur studies grounded in anatomical coat research and primary fibre-scattering literature. See [fur/FUR_REPORT.md](fur/FUR_REPORT.md) for the source-and-technique matrix, comparative QA sheets, and known limitations.

| [Zebra flank](fur/lib/01_zebra_flank.glsl) | [Rex rabbit flank](fur/lib/02_rex_rabbit_flank.glsl) | [Merino sheep fleece](fur/lib/03_merino_sheep_fleece.glsl) |
| :---: | :---: | :---: |
| [![Zebra flank render](previews/fur/01_zebra_flank.jpg)](fur/lib/01_zebra_flank.glsl) | [![Rex rabbit flank render](previews/fur/02_rex_rabbit_flank.jpg)](fur/lib/02_rex_rabbit_flank.glsl) | [![Merino sheep fleece render](previews/fur/03_merino_sheep_fleece.jpg)](fur/lib/03_merino_sheep_fleece.glsl) |
| **[Red fox brush](fur/lib/04_red_fox_brush.glsl)** | **[Lion mane](fur/lib/05_lion_mane.glsl)** | **[Musk ox skirt](fur/lib/06_musk_ox_skirt.glsl)** |
| [![Red fox brush render](previews/fur/04_red_fox_brush.jpg)](fur/lib/04_red_fox_brush.glsl) | [![Lion mane render](previews/fur/05_lion_mane.jpg)](fur/lib/05_lion_mane.glsl) | [![Musk ox skirt render](previews/fur/06_musk_ox_skirt.jpg)](fur/lib/06_musk_ox_skirt.glsl) |
| **[Wild boar shoulder](fur/lib/07_wild_boar_shoulder.glsl)** | **[Sea otter coat](fur/lib/08_sea_otter_coat.glsl)** | **[Polar bear coat](fur/lib/09_polar_bear_coat.glsl)** |
| [![Wild boar shoulder render](previews/fur/07_wild_boar_shoulder.jpg)](fur/lib/07_wild_boar_shoulder.glsl) | [![Sea otter coat render](previews/fur/08_sea_otter_coat.jpg)](fur/lib/08_sea_otter_coat.glsl) | [![Polar bear coat render](previews/fur/09_polar_bear_coat.jpg)](fur/lib/09_polar_bear_coat.glsl) |
| **[North American porcupine](fur/lib/10_porcupine_quills_fur.glsl)** |  |  |
| [![North American porcupine render](previews/fur/10_porcupine_quills_fur.jpg)](fur/lib/10_porcupine_quills_fur.glsl) |  |  |

## Fibre rendering and relighting studies

Ten fibre architectures with analytic fibre shading and matched-camera relighting presets, each one standalone GLSL ES 3.00 fragment shader. Uniforms, reference cameras, approximations, QA record and limitations are in [fibres/README.md](fibres/README.md). For matched-camera lighting comparisons, see [fibres/review/relighting_comparison.png](fibres/review/relighting_comparison.png).

| [Milkweed seed tuft](fibres/lib/01_milkweed_seed.glsl) | [Dew on spider web](fibres/lib/02_spider_web_dew.glsl) | [Translucent silk membrane](fibres/lib/03_silk_membrane.glsl) |
| :---: | :---: | :---: |
| [![Milkweed seed tuft render](previews/fibres/01_milkweed_seed.jpg)](fibres/lib/01_milkweed_seed.glsl) | [![Dew on spider web render](previews/fibres/02_spider_web_dew.jpg)](fibres/lib/02_spider_web_dew.glsl) | [![Translucent silk membrane render](previews/fibres/03_silk_membrane.jpg)](fibres/lib/03_silk_membrane.glsl) |
| **[Torn paper edge](fibres/lib/04_torn_paper_edge.glsl)** | **[Bent glass-fibre bundle](fibres/lib/05_glass_fibre_bundle.glsl)** | **[Copper wire wool](fibres/lib/06_copper_wire_wool.glsl)** |
| [![Torn paper edge render](previews/fibres/04_torn_paper_edge.jpg)](fibres/lib/04_torn_paper_edge.glsl) | [![Bent glass-fibre bundle render](previews/fibres/05_glass_fibre_bundle.jpg)](fibres/lib/05_glass_fibre_bundle.glsl) | [![Copper wire wool render](previews/fibres/06_copper_wire_wool.jpg)](fibres/lib/06_copper_wire_wool.glsl) |
| **[Splayed carbon-fibre tow](fibres/lib/07_carbon_fibre_tow.glsl)** | **[Dry grass awns](fibres/lib/08_dry_grass_awns.glsl)** | **[Frayed hemp rope end](fibres/lib/09_hemp_rope_end.glsl)** |
| [![Splayed carbon-fibre tow render](previews/fibres/07_carbon_fibre_tow.jpg)](fibres/lib/07_carbon_fibre_tow.glsl) | [![Dry grass awns render](previews/fibres/08_dry_grass_awns.jpg)](fibres/lib/08_dry_grass_awns.glsl) | [![Frayed hemp rope end render](previews/fibres/09_hemp_rope_end.jpg)](fibres/lib/09_hemp_rope_end.glsl) |
| **[Hyphal mat](fibres/lib/10_hyphal_mat.glsl)** |  |  |
| [![Hyphal mat render](previews/fibres/10_hyphal_mat.jpg)](fibres/lib/10_hyphal_mat.glsl) |  |  |

## Shared wind deformation

The [wind functions](common/wind.glsl) provide a shared world-space velocity field, passive particle advection and anchored deformation in any object-space coordinate system. Supply an attachment, axis, flexible length and wind direction. Mesh vertices use the forward map. Procedural surfaces, volumes and material lookups can use the inverse map. [Integration examples and marching bounds](common/WIND.md)

## Leaf studies

Standalone fragment shaders; no texture or mesh inputs. Set `uResolution` to the drawing-buffer size. The default camera and light reproduce the hero; `uLightPreset` 1–3 selects backlight, raking light or underside lighting. Move `uCamPos` below the blade to see its underside.

Ginkgo supports a five-second wind loop. Set `uWindStrength` between 0 and 1 and pass seconds to `uTime`. For a fixed camera while changing strength, set `uCamFov` to 46 degrees. [Model and validation](leaves/GINKGO_WIND.md)

The grass blade accepts the same wind-strength and time controls. Its three-gust cycle lasts 15 seconds. For a patch, pass each blade’s planted world position to `uWindAnchorWorld`, assign a stable unsigned `uWindID`, and use one shared `uWindWaveVector` (downwind unit vector divided by gust wavelength). Set `uWindDirection` in blade-local coordinates when rotating instances. The basal sheath stays fixed. [Grass shader](leaves/lib/10_grass_blade.glsl) · [Wind field and units](common/WIND.md)

The fern uses the grass wind controls and 15-second cycle. The central stalk carries all leaflet attachments through the bend. Each leaflet adds a smaller flex that grows toward its free end. Leave `uWindStrength` at zero for the original still frond. [Fern shader](leaves/lib/07_fern_frond.glsl)

| [Ginkgo](leaves/lib/01_ginkgo.glsl) | [Japanese maple](leaves/lib/02_japanese_maple.glsl) | [English oak](leaves/lib/03_english_oak.glsl) |
| :---: | :---: | :---: |
| [![Ginkgo render](previews/leaves/01_ginkgo.jpg)](leaves/lib/01_ginkgo.glsl) | [![Japanese maple render](previews/leaves/02_japanese_maple.jpg)](leaves/lib/02_japanese_maple.glsl) | [![English oak render](previews/leaves/03_english_oak.jpg)](leaves/lib/03_english_oak.glsl) |
| **[Mature Monstera](leaves/lib/04_monstera.glsl)** | **[Lotus](leaves/lib/05_lotus.glsl)** | **[Southern magnolia](leaves/lib/06_southern_magnolia.glsl)** |
| [![Mature Monstera render](previews/leaves/04_monstera.jpg)](leaves/lib/04_monstera.glsl) | [![Lotus render](previews/leaves/05_lotus.jpg)](leaves/lib/05_lotus.glsl) | [![Southern magnolia render](previews/leaves/06_southern_magnolia.jpg)](leaves/lib/06_southern_magnolia.glsl) |
| **[Fern frond](leaves/lib/07_fern_frond.glsl)** | **[Olive](leaves/lib/08_olive.glsl)** | **[Pine needle fascicle](leaves/lib/09_pine_fascicle.glsl)** |
| [![Fern frond render](previews/leaves/07_fern_frond.jpg)](leaves/lib/07_fern_frond.glsl) | [![Olive render](previews/leaves/08_olive.jpg)](leaves/lib/08_olive.glsl) | [![Pine needle fascicle render](previews/leaves/09_pine_fascicle.jpg)](leaves/lib/09_pine_fascicle.glsl) |
| **[Grass blade](leaves/lib/10_grass_blade.glsl)** |  |  |
| [![Grass blade render](previews/leaves/10_grass_blade.jpg)](leaves/lib/10_grass_blade.glsl) |  |  |

## Procedural terrain studies

Thirty standalone WebGL2 fragment shaders across three series. See the [terrain guide](terrain/README.md) for controls.

### Series I

| [Glaciated alpine valley](terrain/lib/01_glacial_trough.glsl) | [Wind-shaped dune sea](terrain/lib/02_dune_sea.glsl) | [Layered sandstone canyon](terrain/lib/03_bedded_canyon.glsl) |
| :---: | :---: | :---: |
| [![Glaciated alpine trough](previews/terrain/01_glacial_trough.jpg)](terrain/lib/01_glacial_trough.glsl) | [![Transverse dunes](previews/terrain/02_dune_sea.jpg)](terrain/lib/02_dune_sea.glsl) | [![Incised sandstone beds](previews/terrain/03_bedded_canyon.jpg)](terrain/lib/03_bedded_canyon.glsl) |
| **[Clay badlands](terrain/lib/04_clay_badlands.glsl)** | **[Volcanic basalt coast](terrain/lib/05_basalt_headland.glsl)** | **[Tropical tower karst](terrain/lib/06_tower_karst.glsl)** |
| [![Clay rills and divides](previews/terrain/04_clay_badlands.jpg)](terrain/lib/04_clay_badlands.glsl) | [![Jointed basalt shore](previews/terrain/05_basalt_headland.jpg)](terrain/lib/05_basalt_headland.glsl) | [![Isolated limestone towers](previews/terrain/06_tower_karst.jpg)](terrain/lib/06_tower_karst.glsl) |
| **[Braided glacial outwash](terrain/lib/07_braided_outwash.glsl)** | **[Tidal salt marsh](terrain/lib/08_tidal_marsh.glsl)** | **[Deglaciated granite slab and tarn](terrain/lib/09_granite_tarn.glsl)** |
| [![Shallow braided outwash channels](previews/terrain/07_braided_outwash.jpg)](terrain/lib/07_braided_outwash.glsl) | [![Tidal creek network](previews/terrain/08_tidal_marsh.jpg)](terrain/lib/08_tidal_marsh.glsl) | [![Granite slabs enclosing a tarn](previews/terrain/09_granite_tarn.jpg)](terrain/lib/09_granite_tarn.glsl) |
| **[Periglacial tundra](terrain/lib/10_polygon_tundra.glsl)** |  |  |
| [![Polygon rims and thaw ponds](previews/terrain/10_polygon_tundra.jpg)](terrain/lib/10_polygon_tundra.glsl) |  |  |

### Series II

| [Meteorite impact crater](terrain/lib/11_impact_crater.glsl) | [Folded sedimentary hogbacks](terrain/lib/12_folded_hogbacks.glsl) | [Breached cinder cone and lava field](terrain/lib/13_scoria_breach.glsl) |
| :---: | :---: | :---: |
| [![Meteorite impact crater](previews/terrain/11_impact_crater.jpg)](terrain/lib/11_impact_crater.glsl) | [![Folded sedimentary hogbacks](previews/terrain/12_folded_hogbacks.jpg)](terrain/lib/12_folded_hogbacks.glsl) | [![Breached cinder cone and lava field](previews/terrain/13_scoria_breach.jpg)](terrain/lib/13_scoria_breach.glsl) |
| **[Tropical coral atoll](terrain/lib/14_reef_pass.glsl)** | **[Evaporite salar](terrain/lib/15_evaporite_salar.glsl)** | **[Wind-eroded yardangs](terrain/lib/16_yardang_corridor.glsl)** |
| [![Tropical coral atoll](previews/terrain/14_reef_pass.jpg)](terrain/lib/14_reef_pass.glsl) | [![Evaporite salar](previews/terrain/15_evaporite_salar.jpg)](terrain/lib/15_evaporite_salar.glsl) | [![Wind-eroded yardangs](previews/terrain/16_yardang_corridor.jpg)](terrain/lib/16_yardang_corridor.glsl) |
| **[Geothermal sinter terraces](terrain/lib/17_sinter_steps.glsl)** | **[Submarine hydrothermal vents](terrain/lib/18_sulfide_vents.glsl)** | **[Faulted rift escarpment](terrain/lib/19_rift_front.glsl)** |
| [![Geothermal sinter terraces](previews/terrain/17_sinter_steps.jpg)](terrain/lib/17_sinter_steps.glsl) | [![Submarine hydrothermal vents](previews/terrain/18_sulfide_vents.jpg)](terrain/lib/18_sulfide_vents.glsl) | [![Faulted rift escarpment](previews/terrain/19_rift_front.jpg)](terrain/lib/19_rift_front.glsl) |
| **[Rock-avalanche runout](terrain/lib/20_avalanche_runout.glsl)** |  |  |
| [![Rock-avalanche runout](previews/terrain/20_avalanche_runout.jpg)](terrain/lib/20_avalanche_runout.glsl) |  |  |

### Series III — Four seasons

| [Spring chalk downs](terrain/lib/21_chalk_coombes.glsl) | [Spring prairie potholes](terrain/lib/22_prairie_potholes.glsl) |  |
| :---: | :---: | :---: |
| [![Spring chalk downs](previews/terrain/21_chalk_coombes.jpg)](terrain/lib/21_chalk_coombes.glsl) | [![Spring prairie potholes](previews/terrain/22_prairie_potholes.jpg)](terrain/lib/22_prairie_potholes.glsl) |  |
| **[Summer coastal redwood ravine](terrain/lib/23_redwood_ravine.glsl)** | **[Summer tepui cloud forest](terrain/lib/24_tepui_cloud_forest.glsl)** | **[Summer lateritic savanna](terrain/lib/25_lateritic_savanna.glsl)** |
| [![Summer coastal redwood ravine](previews/terrain/23_redwood_ravine.jpg)](terrain/lib/23_redwood_ravine.glsl) | [![Summer tepui cloud forest](previews/terrain/24_tepui_cloud_forest.jpg)](terrain/lib/24_tepui_cloud_forest.glsl) | [![Summer lateritic savanna](previews/terrain/25_lateritic_savanna.jpg)](terrain/lib/25_lateritic_savanna.glsl) |
| **[Autumn drumlin country](terrain/lib/26_autumn_drumlins.glsl)** | **[Autumn birch and peat upland](terrain/lib/27_birch_peat_upland.glsl)** |  |
| [![Autumn drumlin country](previews/terrain/26_autumn_drumlins.jpg)](terrain/lib/26_autumn_drumlins.glsl) | [![Autumn birch and peat upland](previews/terrain/27_birch_peat_upland.jpg)](terrain/lib/27_birch_peat_upland.glsl) |  |
| **[Winter corniced ridge](terrain/lib/28_corniced_ridge.glsl)** | **[Winter spruce basin and frozen lake](terrain/lib/29_spruce_ice_lake.glsl)** | **[Winter sea-ice pressure ridge](terrain/lib/30_pressure_ice.glsl)** |
| [![Winter corniced ridge](previews/terrain/28_corniced_ridge.jpg)](terrain/lib/28_corniced_ridge.glsl) | [![Winter spruce basin and frozen lake](previews/terrain/29_spruce_ice_lake.jpg)](terrain/lib/29_spruce_ice_lake.glsl) | [![Winter sea-ice pressure ridge](previews/terrain/30_pressure_ice.jpg)](terrain/lib/30_pressure_ice.glsl) |

## Volume studies

[Running the collection, research and validation](volumes/README.md)

| [Backlit cumulus](volumes/lib/01_backlit_cumulus.glsl) | [Self shadowed plume](volumes/lib/02_self_shadowed_plume.glsl) | [Moving oculus](volumes/lib/03_moving_oculus.glsl) |
| :---: | :---: | :---: |
| [![Backlit cumulus render](previews/volumes/01_backlit_cumulus.jpg)](volumes/lib/01_backlit_cumulus.glsl) | [![Self shadowed plume render](previews/volumes/02_self_shadowed_plume.jpg)](volumes/lib/02_self_shadowed_plume.glsl) | [![Moving oculus render](previews/volumes/03_moving_oculus.jpg)](volumes/lib/03_moving_oculus.glsl) |
| **[Valley inversion](volumes/lib/04_valley_inversion.glsl)** | **[Vortex ring](volumes/lib/05_vortex_ring.glsl)** | **[Slatted window](volumes/lib/06_slatted_window.glsl)** |
| [![Valley inversion render](previews/volumes/04_valley_inversion.jpg)](volumes/lib/04_valley_inversion.glsl) | [![Vortex ring render](previews/volumes/05_vortex_ring.jpg)](volumes/lib/05_vortex_ring.glsl) | [![Slatted window render](previews/volumes/06_slatted_window.jpg)](volumes/lib/06_slatted_window.glsl) |
| **[Sweeping searchlight](volumes/lib/07_sweeping_searchlight.glsl)** | **[Dust devil](volumes/lib/08_dust_devil.glsl)** | **[Underwater shimmer](volumes/lib/09_underwater_shimmer.glsl)** |
| [![Sweeping searchlight render](previews/volumes/07_sweeping_searchlight.jpg)](volumes/lib/07_sweeping_searchlight.glsl) | [![Dust devil render](previews/volumes/08_dust_devil.jpg)](volumes/lib/08_dust_devil.glsl) | [![Underwater shimmer render](previews/volumes/09_underwater_shimmer.jpg)](volumes/lib/09_underwater_shimmer.glsl) |
| **[Eclipse shadow](volumes/lib/10_eclipse_shadow.glsl)** | **[Crossed aerosol beams](volumes/lib/11_crossed_aerosol_beams.glsl)** | **[Chromatic extinction cells](volumes/lib/12_chromatic_extinction_cells.glsl)** |
| [![Eclipse shadow render](previews/volumes/10_eclipse_shadow.jpg)](volumes/lib/10_eclipse_shadow.glsl) | [![Crossed aerosol beams render](previews/volumes/11_crossed_aerosol_beams.jpg)](volumes/lib/11_crossed_aerosol_beams.glsl) | [![Chromatic extinction cells render](previews/volumes/12_chromatic_extinction_cells.jpg)](volumes/lib/12_chromatic_extinction_cells.glsl) |
| **[Auroral curtain](volumes/lib/13_auroral_curtain.glsl)** | **[Soot flame](volumes/lib/14_soot_flame.glsl)** | **[Twilight limb](volumes/lib/15_twilight_limb.glsl)** |
| [![Auroral curtain render](previews/volumes/13_auroral_curtain.jpg)](volumes/lib/13_auroral_curtain.glsl) | [![Soot flame render](previews/volumes/14_soot_flame.jpg)](volumes/lib/14_soot_flame.glsl) | [![Twilight limb render](previews/volumes/15_twilight_limb.jpg)](volumes/lib/15_twilight_limb.glsl) |
| **[Laser sheet billows](volumes/lib/16_laser_sheet_billows.glsl)** | **[Embedded lantern](volumes/lib/17_embedded_lantern.glsl)** | **[Mist against backdrop](volumes/lib/18_mist_against_backdrop.glsl)** |
| [![Laser sheet billows render](previews/volumes/16_laser_sheet_billows.jpg)](volumes/lib/16_laser_sheet_billows.glsl) | [![Embedded lantern render](previews/volumes/17_embedded_lantern.jpg)](volumes/lib/17_embedded_lantern.glsl) | [![Mist against backdrop render](previews/volumes/18_mist_against_backdrop.jpg)](volumes/lib/18_mist_against_backdrop.glsl) |
| **[Shock cells](volumes/lib/19_shock_cells.glsl)** | **[Second scatter cloud](volumes/lib/20_second_scatter_cloud.glsl)** | **[Dust sheet echo](volumes/lib/21_dust_sheet_echo.glsl)** |
| [![Shock cells render](previews/volumes/19_shock_cells.jpg)](volumes/lib/19_shock_cells.glsl) | [![Second scatter cloud render](previews/volumes/20_second_scatter_cloud.jpg)](volumes/lib/20_second_scatter_cloud.glsl) | [![Dust sheet echo render](previews/volumes/21_dust_sheet_echo.jpg)](volumes/lib/21_dust_sheet_echo.glsl) |
| **[Two deck lidar](volumes/lib/22_two_deck_lidar.glsl)** | **[Range gated fog](volumes/lib/23_range_gated_fog.glsl)** | **[Pulsating dust cavity](volumes/lib/24_pulsating_dust_cavity.glsl)** |
| [![Two deck lidar render](previews/volumes/22_two_deck_lidar.jpg)](volumes/lib/22_two_deck_lidar.glsl) | [![Range gated fog render](previews/volumes/23_range_gated_fog.jpg)](volumes/lib/23_range_gated_fog.glsl) | [![Pulsating dust cavity render](previews/volumes/24_pulsating_dust_cavity.jpg)](volumes/lib/24_pulsating_dust_cavity.glsl) |
| **[Fluorescent dye](volumes/lib/25_fluorescent_dye.glsl)** | **[Bioluminescent wake](volumes/lib/26_bioluminescent_wake.glsl)** | **[Diver colour chart](volumes/lib/27_diver_colour_chart.glsl)** |
| [![Fluorescent dye render](previews/volumes/25_fluorescent_dye.jpg)](volumes/lib/25_fluorescent_dye.glsl) | [![Bioluminescent wake render](previews/volumes/26_bioluminescent_wake.jpg)](volumes/lib/26_bioluminescent_wake.glsl) | [![Diver colour chart render](previews/volumes/27_diver_colour_chart.jpg)](volumes/lib/27_diver_colour_chart.glsl) |
| **[Off axis strobe](volumes/lib/28_off_axis_strobe.glsl)** | **[Cirrus ice halo](volumes/lib/29_cirrus_ice_halo.glsl)** | **[Plate crystal sundogs](volumes/lib/30_plate_crystal_sundogs.glsl)** |
| [![Off axis strobe render](previews/volumes/28_off_axis_strobe.jpg)](volumes/lib/28_off_axis_strobe.glsl) | [![Cirrus ice halo render](previews/volumes/29_cirrus_ice_halo.jpg)](volumes/lib/29_cirrus_ice_halo.glsl) | [![Plate crystal sundogs render](previews/volumes/30_plate_crystal_sundogs.jpg)](volumes/lib/30_plate_crystal_sundogs.glsl) |
| **[Ice plate light pillar](volumes/lib/31_ice_plate_light_pillar.glsl)** | **[Lunar corona](volumes/lib/32_lunar_corona.glsl)** | **[Aircraft glory](volumes/lib/33_aircraft_glory.glsl)** |
| [![Ice plate light pillar render](previews/volumes/31_ice_plate_light_pillar.jpg)](volumes/lib/31_ice_plate_light_pillar.glsl) | [![Lunar corona render](previews/volumes/32_lunar_corona.jpg)](volumes/lib/32_lunar_corona.glsl) | [![Aircraft glory render](previews/volumes/33_aircraft_glory.jpg)](volumes/lib/33_aircraft_glory.glsl) |
| **[Fogbow to rainbow](volumes/lib/34_fogbow_to_rainbow.glsl)** | **[Polarized skylight](volumes/lib/35_polarized_skylight.glsl)** | **[Milk pencil beam](volumes/lib/36_milk_pencil_beam.glsl)** |
| [![Fogbow to rainbow render](previews/volumes/34_fogbow_to_rainbow.jpg)](volumes/lib/34_fogbow_to_rainbow.glsl) | [![Polarized skylight render](previews/volumes/35_polarized_skylight.jpg)](volumes/lib/35_polarized_skylight.glsl) | [![Milk pencil beam render](previews/volumes/36_milk_pencil_beam.jpg)](volumes/lib/36_milk_pencil_beam.glsl) |
| **[Marble relief](volumes/lib/37_marble_relief.glsl)** | **[Nebula pair](volumes/lib/38_nebula_pair.glsl)** | **[Zodiacal dust disk](volumes/lib/39_zodiacal_dust_disk.glsl)** |
| [![Marble relief render](previews/volumes/37_marble_relief.jpg)](volumes/lib/37_marble_relief.glsl) | [![Nebula pair render](previews/volumes/38_nebula_pair.jpg)](volumes/lib/38_nebula_pair.glsl) | [![Zodiacal dust disk render](previews/volumes/39_zodiacal_dust_disk.jpg)](volumes/lib/39_zodiacal_dust_disk.glsl) |
| **[Night limb airglow](volumes/lib/40_night_limb_airglow.glsl)** |  |  |
| [![Night limb airglow render](previews/volumes/40_night_limb_airglow.jpg)](volumes/lib/40_night_limb_airglow.glsl) |  |  |

## Interface studies

[Running the collection, research and validation](interfaces/README.md)

| [Half filled tumbler](interfaces/lib/01_half_filled_tumbler.glsl) | [Oil over water](interfaces/lib/02_oil_over_water.glsl) | [Entrained bubbles](interfaces/lib/03_entrained_bubbles.glsl) |
| :---: | :---: | :---: |
| [![Half filled tumbler render](previews/interfaces/01_half_filled_tumbler.jpg)](interfaces/lib/01_half_filled_tumbler.glsl) | [![Oil over water render](previews/interfaces/02_oil_over_water.jpg)](interfaces/lib/02_oil_over_water.glsl) | [![Entrained bubbles render](previews/interfaces/03_entrained_bubbles.jpg)](interfaces/lib/03_entrained_bubbles.glsl) |
| **[Fluted crystal](interfaces/lib/04_fluted_crystal.glsl)** | **[Submerged lens](interfaces/lib/05_submerged_lens.glsl)** | **[Inverted air bell](interfaces/lib/06_inverted_air_bell.glsl)** |
| [![Fluted crystal render](previews/interfaces/04_fluted_crystal.jpg)](interfaces/lib/04_fluted_crystal.glsl) | [![Submerged lens render](previews/interfaces/05_submerged_lens.jpg)](interfaces/lib/05_submerged_lens.glsl) | [![Inverted air bell render](previews/interfaces/06_inverted_air_bell.jpg)](interfaces/lib/06_inverted_air_bell.glsl) |
| **[Dye cuvette](interfaces/lib/07_dye_cuvette.glsl)** | **[Ripple dish](interfaces/lib/08_ripple_dish.glsl)** | **[Pendant drop](interfaces/lib/09_pendant_drop.glsl)** |
| [![Dye cuvette render](previews/interfaces/07_dye_cuvette.jpg)](interfaces/lib/07_dye_cuvette.glsl) | [![Ripple dish render](previews/interfaces/08_ripple_dish.jpg)](interfaces/lib/08_ripple_dish.glsl) | [![Pendant drop render](previews/interfaces/09_pendant_drop.jpg)](interfaces/lib/09_pendant_drop.glsl) |
| **[Dispersive prism](interfaces/lib/10_dispersive_prism.glsl)** |  |  |
| [![Dispersive prism render](previews/interfaces/10_dispersive_prism.jpg)](interfaces/lib/10_dispersive_prism.glsl) |  |  |

## Mechanical parts

| [Mating screw threads](mechanical/lib/01_mating_screw_threads.glsl) | [Involute gear pair](mechanical/lib/02_involute_gear_pair.glsl) | [Ratchet and pawl](mechanical/lib/03_ratchet_and_pawl.glsl) |
| :---: | :---: | :---: |
| [![Mating screw threads render](previews/mechanical/01_mating_screw_threads.jpg)](mechanical/lib/01_mating_screw_threads.glsl) | [![Involute gear pair render](previews/mechanical/02_involute_gear_pair.jpg)](mechanical/lib/02_involute_gear_pair.glsl) | [![Ratchet and pawl render](previews/mechanical/03_ratchet_and_pawl.jpg)](mechanical/lib/03_ratchet_and_pawl.glsl) |
| **[Roller-chain links](mechanical/lib/04_roller_chain_links.glsl)** | **[Toothed timing belt](mechanical/lib/05_toothed_timing_belt.glsl)** | **[Closed-end compression spring](mechanical/lib/06_closed_end_compression_spring.glsl)** |
| [![Roller-chain links render](previews/mechanical/04_roller_chain_links.jpg)](mechanical/lib/04_roller_chain_links.glsl) | [![Toothed timing belt render](previews/mechanical/05_toothed_timing_belt.jpg)](mechanical/lib/05_toothed_timing_belt.glsl) | [![Closed-end compression spring render](previews/mechanical/06_closed_end_compression_spring.jpg)](mechanical/lib/06_closed_end_compression_spring.glsl) |
| **[Caged ball bearing](mechanical/lib/07_caged_ball_bearing.glsl)** | **[Universal joint](mechanical/lib/08_universal_joint.glsl)** | **[Telescoping tube with collar](mechanical/lib/09_telescoping_tube_with_collar.glsl)** |
| [![Caged ball bearing render](previews/mechanical/07_caged_ball_bearing.jpg)](mechanical/lib/07_caged_ball_bearing.glsl) | [![Universal joint render](previews/mechanical/08_universal_joint.jpg)](mechanical/lib/08_universal_joint.glsl) | [![Telescoping tube with collar render](previews/mechanical/09_telescoping_tube_with_collar.jpg)](mechanical/lib/09_telescoping_tube_with_collar.glsl) |
| **[Cam and follower](mechanical/lib/10_cam_and_follower.glsl)** | **[Interleaved hinge knuckles](mechanical/lib/11_interleaved_hinge_knuckles.glsl)** |  |
| [![Cam and follower render](previews/mechanical/10_cam_and_follower.jpg)](mechanical/lib/10_cam_and_follower.glsl) | [![Interleaved hinge knuckles render](previews/mechanical/11_interleaved_hinge_knuckles.jpg)](mechanical/lib/11_interleaved_hinge_knuckles.glsl) |  |

## Construction, joinery and masonry

| [Dovetail joint](construction/lib/01_dovetail_joint.glsl) | [Mortise and tenon](construction/lib/02_mortise_and_tenon.glsl) | [Scarf joint](construction/lib/03_scarf_joint.glsl) |
| :---: | :---: | :---: |
| [![Dovetail joint render](previews/construction/01_dovetail_joint.jpg)](construction/lib/01_dovetail_joint.glsl) | [![Mortise and tenon render](previews/construction/02_mortise_and_tenon.jpg)](construction/lib/02_mortise_and_tenon.glsl) | [![Scarf joint render](previews/construction/03_scarf_joint.jpg)](construction/lib/03_scarf_joint.glsl) |
| **[Tongue-and-groove boards](construction/lib/04_tongue_and_groove_boards.glsl)** | **[Exposed plywood plies](construction/lib/05_exposed_plywood_plies.glsl)** | **[Lapped corrugated sheet](construction/lib/06_lapped_corrugated_sheet.glsl)** |
| [![Tongue-and-groove boards render](previews/construction/04_tongue_and_groove_boards.jpg)](construction/lib/04_tongue_and_groove_boards.glsl) | [![Exposed plywood plies render](previews/construction/05_exposed_plywood_plies.jpg)](construction/lib/05_exposed_plywood_plies.glsl) | [![Lapped corrugated sheet render](previews/construction/06_lapped_corrugated_sheet.jpg)](construction/lib/06_lapped_corrugated_sheet.glsl) |
| **[Standing-seam metal fold](construction/lib/07_standing_seam_metal_fold.glsl)** | **[Brick bond with recessed mortar, including Flemish bond](construction/lib/08_flemish_brick_bond.glsl)** | **[Wedge-shaped arch stones](construction/lib/09_wedge_shaped_arch_stones.glsl)** |
| [![Standing-seam metal fold render](previews/construction/07_standing_seam_metal_fold.jpg)](construction/lib/07_standing_seam_metal_fold.glsl) | [![Brick bond with recessed mortar, including Flemish bond render](previews/construction/08_flemish_brick_bond.jpg)](construction/lib/08_flemish_brick_bond.glsl) | [![Wedge-shaped arch stones render](previews/construction/09_wedge_shaped_arch_stones.jpg)](construction/lib/09_wedge_shaped_arch_stones.glsl) |
| **[Overlapping slate shingles](construction/lib/10_overlapping_slate_shingles.glsl)** | **[Lead strips joining stained glass](construction/lib/11_lead_strips_joining_stained_glass.glsl)** | **[Dry-stone wall](construction/lib/12_dry_stone_wall.glsl)** |
| [![Overlapping slate shingles render](previews/construction/10_overlapping_slate_shingles.jpg)](construction/lib/10_overlapping_slate_shingles.glsl) | [![Lead strips joining stained glass render](previews/construction/11_lead_strips_joining_stained_glass.jpg)](construction/lib/11_lead_strips_joining_stained_glass.glsl) | [![Dry-stone wall render](previews/construction/12_dry_stone_wall.jpg)](construction/lib/12_dry_stone_wall.glsl) |
| **[Clay roof tiles](construction/lib/13_clay_roof_tiles.glsl)** | **[Cobblestones](construction/lib/14_cobblestones.glsl)** | **[Glass curtain wall](construction/lib/15_glass_curtain_wall.glsl)** |
| [![Clay roof tiles render](previews/construction/13_clay_roof_tiles.jpg)](construction/lib/13_clay_roof_tiles.glsl) | [![Cobblestones render](previews/construction/14_cobblestones.jpg)](construction/lib/14_cobblestones.glsl) | [![Glass curtain wall render](previews/construction/15_glass_curtain_wall.jpg)](construction/lib/15_glass_curtain_wall.glsl) |

## Textiles

| [Stockinette knit loops](textiles/lib/01_stockinette_knit_loops.glsl) | [Cable-knit crossings](textiles/lib/02_cable_knit_crossings.glsl) | [Crochet chain](textiles/lib/03_crochet_chain.glsl) |
| :---: | :---: | :---: |
| [![Stockinette knit loops render](previews/textiles/01_stockinette_knit_loops.jpg)](textiles/lib/01_stockinette_knit_loops.glsl) | [![Cable-knit crossings render](previews/textiles/02_cable_knit_crossings.jpg)](textiles/lib/02_cable_knit_crossings.glsl) | [![Crochet chain render](previews/textiles/03_crochet_chain.jpg)](textiles/lib/03_crochet_chain.glsl) |
| **[Bobbin-lace junctions](textiles/lib/04_bobbin_lace_junctions.glsl)** | **[Terry-cloth loop pile](textiles/lib/05_terry_cloth_loop_pile.glsl)** | **[Satin-stitch embroidery following a contour](textiles/lib/06_satin_stitch_embroidery_following_a_contour.glsl)** |
| [![Bobbin-lace junctions render](previews/textiles/04_bobbin_lace_junctions.jpg)](textiles/lib/04_bobbin_lace_junctions.glsl) | [![Terry-cloth loop pile render](previews/textiles/05_terry_cloth_loop_pile.jpg)](textiles/lib/05_terry_cloth_loop_pile.glsl) | [![Satin-stitch embroidery following a contour render](previews/textiles/06_satin_stitch_embroidery_following_a_contour.jpg)](textiles/lib/06_satin_stitch_embroidery_following_a_contour.glsl) |
| **[Zipper teeth and slider](textiles/lib/07_zipper_teeth_and_slider.glsl)** | **[Two-thread lockstitch seam](textiles/lib/08_two_thread_lockstitch_seam.glsl)** | **[Quilted batting between stitches](textiles/lib/09_quilted_batting_between_stitches.glsl)** |
| [![Zipper teeth and slider render](previews/textiles/07_zipper_teeth_and_slider.jpg)](textiles/lib/07_zipper_teeth_and_slider.glsl) | [![Two-thread lockstitch seam render](previews/textiles/08_two_thread_lockstitch_seam.jpg)](textiles/lib/08_two_thread_lockstitch_seam.glsl) | [![Quilted batting between stitches render](previews/textiles/09_quilted_batting_between_stitches.jpg)](textiles/lib/09_quilted_batting_between_stitches.glsl) |
| **[Woven selvedge](textiles/lib/10_woven_selvedge.glsl)** | **[Unraveling knit with a dropped stitch](textiles/lib/11_unraveling_knit_with_a_dropped_stitch.glsl)** | **[Velvet](textiles/lib/12_velvet.glsl)** |
| [![Woven selvedge render](previews/textiles/10_woven_selvedge.jpg)](textiles/lib/10_woven_selvedge.glsl) | [![Unraveling knit with a dropped stitch render](previews/textiles/11_unraveling_knit_with_a_dropped_stitch.jpg)](textiles/lib/11_unraveling_knit_with_a_dropped_stitch.glsl) | [![Velvet render](previews/textiles/12_velvet.jpg)](textiles/lib/12_velvet.glsl) |
| **[Corduroy](textiles/lib/13_corduroy.glsl)** | **[Chainmail](textiles/lib/14_chainmail.glsl)** | **[Sequins](textiles/lib/15_sequins.glsl)** |
| [![Corduroy render](previews/textiles/13_corduroy.jpg)](textiles/lib/13_corduroy.glsl) | [![Chainmail render](previews/textiles/14_chainmail.jpg)](textiles/lib/14_chainmail.glsl) | [![Sequins render](previews/textiles/15_sequins.jpg)](textiles/lib/15_sequins.glsl) |

## Wear, deposits and ageing

| [Directional scuff scratches](wear/lib/01_directional_scuff_scratches.glsl) | [Contact wear on handled high spots](wear/lib/02_contact_wear_on_handled_high_spots.glsl) | [Fretting marks around a joint](wear/lib/03_fretting_marks_around_a_joint.glsl) |
| :---: | :---: | :---: |
| [![Directional scuff scratches render](previews/wear/01_directional_scuff_scratches.jpg)](wear/lib/01_directional_scuff_scratches.glsl) | [![Contact wear on handled high spots render](previews/wear/02_contact_wear_on_handled_high_spots.jpg)](wear/lib/02_contact_wear_on_handled_high_spots.glsl) | [![Fretting marks around a joint render](previews/wear/03_fretting_marks_around_a_joint.jpg)](wear/lib/03_fretting_marks_around_a_joint.glsl) |
| **[Pitting corrosion](wear/lib/04_pitting_corrosion.glsl)** | **[Copper verdigris runoff](wear/lib/05_copper_verdigris_runoff.glsl)** | **[Salt efflorescence on masonry](wear/lib/06_salt_efflorescence_on_masonry.glsl)** |
| [![Pitting corrosion render](previews/wear/04_pitting_corrosion.jpg)](wear/lib/04_pitting_corrosion.glsl) | [![Copper verdigris runoff render](previews/wear/05_copper_verdigris_runoff.jpg)](wear/lib/05_copper_verdigris_runoff.glsl) | [![Salt efflorescence on masonry render](previews/wear/06_salt_efflorescence_on_masonry.jpg)](wear/lib/06_salt_efflorescence_on_masonry.glsl) |
| **[Hard-water rings](wear/lib/07_hard_water_rings.glsl)** | **[Greasy fingerprint ridges](wear/lib/08_greasy_fingerprint_ridges.glsl)** | **[Rain-cleaned tracks through dust](wear/lib/09_rain_cleaned_tracks_through_dust.glsl)** |
| [![Hard-water rings render](previews/wear/07_hard_water_rings.jpg)](wear/lib/07_hard_water_rings.glsl) | [![Greasy fingerprint ridges render](previews/wear/08_greasy_fingerprint_ridges.jpg)](wear/lib/08_greasy_fingerprint_ridges.glsl) | [![Rain-cleaned tracks through dust render](previews/wear/09_rain_cleaned_tracks_through_dust.jpg)](wear/lib/09_rain_cleaned_tracks_through_dust.glsl) |
| **[Soot spreading above a vent](wear/lib/10_soot_spreading_above_a_vent.glsl)** | **[Lint trapped along a seam](wear/lib/11_lint_trapped_along_a_seam.glsl)** | **[Rust spread](wear/lib/12_rust_spread.glsl)** |
| [![Soot spreading above a vent render](previews/wear/10_soot_spreading_above_a_vent.jpg)](wear/lib/10_soot_spreading_above_a_vent.glsl) | [![Lint trapped along a seam render](previews/wear/11_lint_trapped_along_a_seam.jpg)](wear/lib/11_lint_trapped_along_a_seam.glsl) | [![Rust spread render](previews/wear/12_rust_spread.jpg)](wear/lib/12_rust_spread.glsl) |
| **[Lichen growth](wear/lib/13_lichen_growth.glsl)** | **[Melting](wear/lib/14_melting.glsl)** | **[Charring front](wear/lib/15_charring_front.glsl)** |
| [![Lichen growth render](previews/wear/13_lichen_growth.jpg)](wear/lib/13_lichen_growth.glsl) | [![Melting render](previews/wear/14_melting.jpg)](wear/lib/14_melting.glsl) | [![Charring front render](previews/wear/15_charring_front.jpg)](wear/lib/15_charring_front.glsl) |
| **[Water staining](wear/lib/16_water_staining.glsl)** |  |  |
| [![Water staining render](previews/wear/16_water_staining.jpg)](wear/lib/16_water_staining.glsl) |  |  |

## Liquid behavior and water surfaces

Set `uTime` to elapsed seconds to see the splash crown develop, the Kelvin wake travel and the shoreline advance and retreat. At zero, each shader shows a representative phase of the motion.

| [Impact splash crown](liquids/lib/01_impact_splash_crown.glsl) | [Expanding capillary-wave packet](liquids/lib/02_expanding_capillary_wave_packet.glsl) | [Coalescing droplet neck](liquids/lib/03_coalescing_droplet_neck.glsl) |
| :---: | :---: | :---: |
| [![Impact splash crown render](previews/liquids/01_impact_splash_crown.jpg)](liquids/lib/01_impact_splash_crown.glsl) | [![Expanding capillary-wave packet render](previews/liquids/02_expanding_capillary_wave_packet.jpg)](liquids/lib/02_expanding_capillary_wave_packet.glsl) | [![Coalescing droplet neck render](previews/liquids/03_coalescing_droplet_neck.jpg)](liquids/lib/03_coalescing_droplet_neck.glsl) |
| **[Rivulet splitting around an obstacle](liquids/lib/04_rivulet_splitting_around_an_obstacle.glsl)** | **[Pinned drop slipping down a surface](liquids/lib/05_pinned_drop_slipping_down_a_surface.glsl)** | **[Capillary bridge between solids](liquids/lib/06_capillary_bridge_between_solids.glsl)** |
| [![Rivulet splitting around an obstacle render](previews/liquids/04_rivulet_splitting_around_an_obstacle.jpg)](liquids/lib/04_rivulet_splitting_around_an_obstacle.glsl) | [![Pinned drop slipping down a surface render](previews/liquids/05_pinned_drop_slipping_down_a_surface.jpg)](liquids/lib/05_pinned_drop_slipping_down_a_surface.glsl) | [![Capillary bridge between solids render](previews/liquids/06_capillary_bridge_between_solids.jpg)](liquids/lib/06_capillary_bridge_between_solids.glsl) |
| **[Kelvin ship wake behind a moving point](liquids/lib/07_kelvin_ship_wake_behind_a_moving_point.glsl)** | **[Shoreline swash and retreat](liquids/lib/08_shoreline_swash_and_retreat.glsl)** | **[Circular hydraulic jump](liquids/lib/09_circular_hydraulic_jump.glsl)** |
| [![Kelvin ship wake behind a moving point render](previews/liquids/07_kelvin_ship_wake_behind_a_moving_point.jpg)](liquids/lib/07_kelvin_ship_wake_behind_a_moving_point.glsl) | [![Shoreline swash and retreat render](previews/liquids/08_shoreline_swash_and_retreat.jpg)](liquids/lib/08_shoreline_swash_and_retreat.glsl) | [![Circular hydraulic jump render](previews/liquids/09_circular_hydraulic_jump.jpg)](liquids/lib/09_circular_hydraulic_jump.glsl) |
| **[Liquid sheet breaking into ligaments](liquids/lib/10_liquid_sheet_breaking_into_ligaments.glsl)** | **[Draining vortex funnel](liquids/lib/11_draining_vortex_funnel.glsl)** | **[Deep-water swell](liquids/lib/12_deep_water_swell.glsl)** |
| [![Liquid sheet breaking into ligaments render](previews/liquids/10_liquid_sheet_breaking_into_ligaments.jpg)](liquids/lib/10_liquid_sheet_breaking_into_ligaments.glsl) | [![Draining vortex funnel render](previews/liquids/11_draining_vortex_funnel.jpg)](liquids/lib/11_draining_vortex_funnel.glsl) | [![Deep-water swell render](previews/liquids/12_deep_water_swell.jpg)](liquids/lib/12_deep_water_swell.glsl) |
| **[Shore break](liquids/lib/13_shore_break.glsl)** | **[Rain rings on a pond](liquids/lib/14_rain_rings_on_a_pond.glsl)** | **[River riffle over cobbles](liquids/lib/15_river_riffle_over_cobbles.glsl)** |
| [![Shore break render](previews/liquids/13_shore_break.jpg)](liquids/lib/13_shore_break.glsl) | [![Rain rings on a pond render](previews/liquids/14_rain_rings_on_a_pond.jpg)](liquids/lib/14_rain_rings_on_a_pond.glsl) | [![River riffle over cobbles render](previews/liquids/15_river_riffle_over_cobbles.jpg)](liquids/lib/15_river_riffle_over_cobbles.glsl) |

## Snow and ice formations

The footprint shader accepts `uPressure` from −1 (untouched snow) to +1 (full compression). Zero shows a partly compressed print.

| [Ribbed icicle growth](ice/lib/01_ribbed_icicle_growth.glsl) | [Windward rime accretion](ice/lib/02_windward_rime_accretion.glsl) | [Clear glaze around a wire](ice/lib/03_clear_glaze_around_a_wire.glsl) |
| :---: | :---: | :---: |
| [![Ribbed icicle growth render](previews/ice/01_ribbed_icicle_growth.jpg)](ice/lib/01_ribbed_icicle_growth.glsl) | [![Windward rime accretion render](previews/ice/02_windward_rime_accretion.jpg)](ice/lib/02_windward_rime_accretion.glsl) | [![Clear glaze around a wire render](previews/ice/03_clear_glaze_around_a_wire.jpg)](ice/lib/03_clear_glaze_around_a_wire.glsl) |
| **[Needle ice lifting soil](ice/lib/04_needle_ice_lifting_soil.glsl)** | **[Buried ice lenses](ice/lib/05_buried_ice_lenses.glsl)** | **[Pancake ice with raised rims](ice/lib/06_pancake_ice_with_raised_rims.glsl)** |
| [![Needle ice lifting soil render](previews/ice/04_needle_ice_lifting_soil.jpg)](ice/lib/04_needle_ice_lifting_soil.glsl) | [![Buried ice lenses render](previews/ice/05_buried_ice_lenses.jpg)](ice/lib/05_buried_ice_lenses.glsl) | [![Pancake ice with raised rims render](previews/ice/06_pancake_ice_with_raised_rims.jpg)](ice/lib/06_pancake_ice_with_raised_rims.glsl) |
| **[Snowmelt sun cups](ice/lib/07_snowmelt_sun_cups.glsl)** | **[Penitente spikes](ice/lib/08_penitente_spikes.glsl)** | **[Refrozen granular crust](ice/lib/09_refrozen_granular_crust.glsl)** |
| [![Snowmelt sun cups render](previews/ice/07_snowmelt_sun_cups.jpg)](ice/lib/07_snowmelt_sun_cups.glsl) | [![Penitente spikes render](previews/ice/08_penitente_spikes.jpg)](ice/lib/08_penitente_spikes.glsl) | [![Refrozen granular crust render](previews/ice/09_refrozen_granular_crust.jpg)](ice/lib/09_refrozen_granular_crust.glsl) |
| **[Compressed footprint with displaced snow](ice/lib/10_compressed_footprint_with_displaced_snow.glsl)** | **[Meltwater channels incised into ice](ice/lib/11_meltwater_channels_incised_into_ice.glsl)** |  |
| [![Compressed footprint with displaced snow render](previews/ice/10_compressed_footprint_with_displaced_snow.jpg)](ice/lib/10_compressed_footprint_with_displaced_snow.glsl) | [![Meltwater channels incised into ice render](previews/ice/11_meltwater_channels_incised_into_ice.jpg)](ice/lib/11_meltwater_channels_incised_into_ice.glsl) |  |

## Plant structures

The pine cone opens as `uOpen` moves from −1 to +1. Its default value of zero shows the scales partway open.

| [Bark lenticels](plants/lib/01_bark_lenticels.glsl) | [Overlapping bud scales](plants/lib/02_overlapping_bud_scales.glsl) | [Pine cone opening with scale angle](plants/lib/03_pine_cone_opening_with_scale_angle.glsl) |
| :---: | :---: | :---: |
| [![Bark lenticels render](previews/plants/01_bark_lenticels.jpg)](plants/lib/01_bark_lenticels.glsl) | [![Overlapping bud scales render](previews/plants/02_overlapping_bud_scales.jpg)](plants/lib/02_overlapping_bud_scales.glsl) | [![Pine cone opening with scale angle render](previews/plants/03_pine_cone_opening_with_scale_angle.jpg)](plants/lib/03_pine_cone_opening_with_scale_angle.glsl) |
| **[Tendril coiling around a support](plants/lib/04_tendril_coiling_around_a_support.glsl)** | **[Buttress-root flare](plants/lib/05_buttress_root_flare.glsl)** | **[Hanging aerial roots](plants/lib/06_hanging_aerial_roots.glsl)** |
| [![Tendril coiling around a support render](previews/plants/04_tendril_coiling_around_a_support.jpg)](plants/lib/04_tendril_coiling_around_a_support.glsl) | [![Buttress-root flare render](previews/plants/05_buttress_root_flare.jpg)](plants/lib/05_buttress_root_flare.glsl) | [![Hanging aerial roots render](previews/plants/06_hanging_aerial_roots.jpg)](plants/lib/06_hanging_aerial_roots.glsl) |
| **[Recurved stem prickles](plants/lib/07_recurved_stem_prickles.glsl)** | **[Winged samara seed](plants/lib/08_winged_samara_seed.glsl)** | **[Packed pomegranate arils](plants/lib/09_packed_pomegranate_arils.glsl)** |
| [![Recurved stem prickles render](previews/plants/07_recurved_stem_prickles.jpg)](plants/lib/07_recurved_stem_prickles.glsl) | [![Winged samara seed render](previews/plants/08_winged_samara_seed.jpg)](plants/lib/08_winged_samara_seed.glsl) | [![Packed pomegranate arils render](previews/plants/09_packed_pomegranate_arils.jpg)](plants/lib/09_packed_pomegranate_arils.glsl) |
| **[Seed pod splitting along a seam](plants/lib/10_seed_pod_splitting_along_a_seam.glsl)** | **[Sunflower seed-head packing](plants/lib/11_sunflower_seed_head_packing.glsl)** | **[Birch bark](plants/lib/12_birch_bark.glsl)** |
| [![Seed pod splitting along a seam render](previews/plants/10_seed_pod_splitting_along_a_seam.jpg)](plants/lib/10_seed_pod_splitting_along_a_seam.glsl) | [![Sunflower seed-head packing render](previews/plants/11_sunflower_seed_head_packing.jpg)](plants/lib/11_sunflower_seed_head_packing.glsl) | [![Birch bark render](previews/plants/12_birch_bark.jpg)](plants/lib/12_birch_bark.glsl) |
| **[Pine bark plates](plants/lib/13_pine_bark_plates.glsl)** | **[Rose petals](plants/lib/14_rose_petals.glsl)** | **[Strawberry](plants/lib/15_strawberry.glsl)** |
| [![Pine bark plates render](previews/plants/13_pine_bark_plates.jpg)](plants/lib/13_pine_bark_plates.glsl) | [![Rose petals render](previews/plants/14_rose_petals.jpg)](plants/lib/14_rose_petals.glsl) | [![Strawberry render](previews/plants/15_strawberry.jpg)](plants/lib/15_strawberry.glsl) |

## Animal surface structures

In the iris study, vary `uDilation` from 0 to 1 to widen the pupil and compress the surrounding fibres while the outer iris stays fixed.

| [Human iris fibres responding to pupil dilation](animal/lib/01_human_iris_fibres_responding_to_pupil_dilation.glsl) | [Compound-eye facets](animal/lib/02_compound_eye_facets.glsl) | [Gecko toe-pad lamellae](animal/lib/03_gecko_toe_pad_lamellae.glsl) |
| :---: | :---: | :---: |
| [![Human iris fibres responding to pupil dilation render](previews/animal/01_human_iris_fibres_responding_to_pupil_dilation.jpg)](animal/lib/01_human_iris_fibres_responding_to_pupil_dilation.glsl) | [![Compound-eye facets render](previews/animal/02_compound_eye_facets.jpg)](animal/lib/02_compound_eye_facets.glsl) | [![Gecko toe-pad lamellae render](previews/animal/03_gecko_toe_pad_lamellae.jpg)](animal/lib/03_gecko_toe_pad_lamellae.glsl) |
| **[Ridged butterfly wing scales](animal/lib/04_ridged_butterfly_wing_scales.glsl)** | **[Radial limpet-shell ribs](animal/lib/05_radial_limpet_shell_ribs.glsl)** | **[Chambered nautilus spiral](animal/lib/06_chambered_nautilus_spiral.glsl)** |
| [![Ridged butterfly wing scales render](previews/animal/04_ridged_butterfly_wing_scales.jpg)](animal/lib/04_ridged_butterfly_wing_scales.glsl) | [![Radial limpet-shell ribs render](previews/animal/05_radial_limpet_shell_ribs.jpg)](animal/lib/05_radial_limpet_shell_ribs.glsl) | [![Chambered nautilus spiral render](previews/animal/06_chambered_nautilus_spiral.jpg)](animal/lib/06_chambered_nautilus_spiral.glsl) |
| **[Hinged bivalve shell with growth lines](animal/lib/07_hinged_bivalve_shell_with_growth_lines.glsl)** | **[Sea-urchin spine sockets](animal/lib/08_sea_urchin_spine_sockets.glsl)** | **[Beetle wing cases opening along a seam](animal/lib/09_beetle_wing_cases_opening_along_a_seam.glsl)** |
| [![Hinged bivalve shell with growth lines render](previews/animal/07_hinged_bivalve_shell_with_growth_lines.jpg)](animal/lib/07_hinged_bivalve_shell_with_growth_lines.glsl) | [![Sea-urchin spine sockets render](previews/animal/08_sea_urchin_spine_sockets.jpg)](animal/lib/08_sea_urchin_spine_sockets.glsl) | [![Beetle wing cases opening along a seam render](previews/animal/09_beetle_wing_cases_opening_along_a_seam.jpg)](animal/lib/09_beetle_wing_cases_opening_along_a_seam.glsl) |
| **[Suction cup with a deformable sealing rim](animal/lib/10_suction_cup_with_a_deformable_sealing_rim.glsl)** | **[Jointed insect antenna](animal/lib/11_jointed_insect_antenna.glsl)** | **[Snake scales](animal/lib/12_snake_scales.glsl)** |
| [![Suction cup with a deformable sealing rim render](previews/animal/10_suction_cup_with_a_deformable_sealing_rim.jpg)](animal/lib/10_suction_cup_with_a_deformable_sealing_rim.glsl) | [![Jointed insect antenna render](previews/animal/11_jointed_insect_antenna.jpg)](animal/lib/11_jointed_insect_antenna.glsl) | [![Snake scales render](previews/animal/12_snake_scales.jpg)](animal/lib/12_snake_scales.glsl) |
| **[Fish scales](animal/lib/13_fish_scales.glsl)** |  |  |
| [![Fish scales render](previews/animal/13_fish_scales.jpg)](animal/lib/13_fish_scales.glsl) |  |  |

## Minerals and crystals

| [Agate slice with bands growing inward from a cavity](minerals/lib/01_agate_slice_with_bands_growing_inward_from_a_cavity.glsl) | [Quartz points lining a geode](minerals/lib/02_quartz_points_lining_a_geode.glsl) | [Splitting mica sheets](minerals/lib/03_splitting_mica_sheets.glsl) |
| :---: | :---: | :---: |
| [![Agate slice with bands growing inward from a cavity render](previews/minerals/01_agate_slice_with_bands_growing_inward_from_a_cavity.jpg)](minerals/lib/01_agate_slice_with_bands_growing_inward_from_a_cavity.glsl) | [![Quartz points lining a geode render](previews/minerals/02_quartz_points_lining_a_geode.jpg)](minerals/lib/02_quartz_points_lining_a_geode.glsl) | [![Splitting mica sheets render](previews/minerals/03_splitting_mica_sheets.jpg)](minerals/lib/03_splitting_mica_sheets.glsl) |
| **[Intergrown pyrite cubes](minerals/lib/04_intergrown_pyrite_cubes.glsl)** | **[Porous travertine](minerals/lib/05_porous_travertine.glsl)** | **[Interlocking granite grains](minerals/lib/06_interlocking_granite_grains.glsl)** |
| [![Intergrown pyrite cubes render](previews/minerals/04_intergrown_pyrite_cubes.jpg)](minerals/lib/04_intergrown_pyrite_cubes.glsl) | [![Porous travertine render](previews/minerals/05_porous_travertine.jpg)](minerals/lib/05_porous_travertine.glsl) | [![Interlocking granite grains render](previews/minerals/06_interlocking_granite_grains.jpg)](minerals/lib/06_interlocking_granite_grains.glsl) |
| **[Garnet crystals embedded in schist](minerals/lib/07_garnet_crystals_embedded_in_schist.glsl)** | **[Fossil fragments in a limestone cut](minerals/lib/08_fossil_fragments_in_a_limestone_cut.glsl)** | **[Crossed metal bands in an etched meteorite](minerals/lib/09_crossed_metal_bands_in_an_etched_meteorite.glsl)** |
| [![Garnet crystals embedded in schist render](previews/minerals/07_garnet_crystals_embedded_in_schist.jpg)](minerals/lib/07_garnet_crystals_embedded_in_schist.glsl) | [![Fossil fragments in a limestone cut render](previews/minerals/08_fossil_fragments_in_a_limestone_cut.jpg)](minerals/lib/08_fossil_fragments_in_a_limestone_cut.glsl) | [![Crossed metal bands in an etched meteorite render](previews/minerals/09_crossed_metal_bands_in_an_etched_meteorite.jpg)](minerals/lib/09_crossed_metal_bands_in_an_etched_meteorite.glsl) |
| **[Branching manganese stains](minerals/lib/10_branching_manganese_stains.glsl)** | **[Oriented inclusions producing a star sapphire](minerals/lib/11_oriented_inclusions_producing_a_star_sapphire.glsl)** | **[Quartz cluster](minerals/lib/12_quartz_cluster.glsl)** |
| [![Branching manganese stains render](previews/minerals/10_branching_manganese_stains.jpg)](minerals/lib/10_branching_manganese_stains.glsl) | [![Oriented inclusions producing a star sapphire render](previews/minerals/11_oriented_inclusions_producing_a_star_sapphire.jpg)](minerals/lib/11_oriented_inclusions_producing_a_star_sapphire.glsl) | [![Quartz cluster render](previews/minerals/12_quartz_cluster.jpg)](minerals/lib/12_quartz_cluster.glsl) |
| **[Bismuth hopper crystal](minerals/lib/13_bismuth_hopper_crystal.glsl)** | **[Labradorite](minerals/lib/14_labradorite.glsl)** |  |
| [![Bismuth hopper crystal render](previews/minerals/13_bismuth_hopper_crystal.jpg)](minerals/lib/13_bismuth_hopper_crystal.glsl) | [![Labradorite render](previews/minerals/14_labradorite.jpg)](minerals/lib/14_labradorite.glsl) |  |

## Paper, pigment, and print

| [Folded paper crease with sheet thickness](print/lib/01_folded_paper_crease_with_sheet_thickness.glsl) | [Corrugated cardboard cutaway](print/lib/02_corrugated_cardboard_cutaway.glsl) | [Translucent watermark](print/lib/03_translucent_watermark.glsl) |
| :---: | :---: | :---: |
| [![Folded paper crease with sheet thickness render](previews/print/01_folded_paper_crease_with_sheet_thickness.jpg)](print/lib/01_folded_paper_crease_with_sheet_thickness.glsl) | [![Corrugated cardboard cutaway render](previews/print/02_corrugated_cardboard_cutaway.jpg)](print/lib/02_corrugated_cardboard_cutaway.glsl) | [![Translucent watermark render](previews/print/03_translucent_watermark.jpg)](print/lib/03_translucent_watermark.glsl) |
| **[Letterpress impression with ink squeeze](print/lib/04_letterpress_impression_with_ink_squeeze.glsl)** | **[Offset halftone rosette](print/lib/05_offset_halftone_rosette.glsl)** | **[Misregistered colour separations](print/lib/06_misregistered_colour_separations.glsl)** |
| [![Letterpress impression with ink squeeze render](previews/print/04_letterpress_impression_with_ink_squeeze.jpg)](print/lib/04_letterpress_impression_with_ink_squeeze.glsl) | [![Offset halftone rosette render](previews/print/05_offset_halftone_rosette.jpg)](print/lib/05_offset_halftone_rosette.glsl) | [![Misregistered colour separations render](previews/print/06_misregistered_colour_separations.jpg)](print/lib/06_misregistered_colour_separations.glsl) |
| **[Watercolor pigment gathering at a drying edge](print/lib/07_watercolor_pigment_gathering_at_a_drying_edge.glsl)** | **[Watercolor backrun bloom](print/lib/08_watercolor_backrun_bloom.glsl)** | **[Graphite catching on paper tooth](print/lib/09_graphite_catching_on_paper_tooth.glsl)** |
| [![Watercolor pigment gathering at a drying edge render](previews/print/07_watercolor_pigment_gathering_at_a_drying_edge.jpg)](print/lib/07_watercolor_pigment_gathering_at_a_drying_edge.glsl) | [![Watercolor backrun bloom render](previews/print/08_watercolor_backrun_bloom.jpg)](print/lib/08_watercolor_backrun_bloom.glsl) | [![Graphite catching on paper tooth render](previews/print/09_graphite_catching_on_paper_tooth.jpg)](print/lib/09_graphite_catching_on_paper_tooth.glsl) |
| **[Dry-brush bristle skips](print/lib/10_dry_brush_bristle_skips.glsl)** | **[Combed marbling bands](print/lib/11_combed_marbling_bands.glsl)** |  |
| [![Dry-brush bristle skips render](previews/print/10_dry_brush_bristle_skips.jpg)](print/lib/10_dry_brush_bristle_skips.glsl) | [![Combed marbling bands render](previews/print/11_combed_marbling_bands.jpg)](print/lib/11_combed_marbling_bands.glsl) |  |

## Optical components

| [Fresnel lens grooves](optics/lib/01_fresnel_lens_grooves.glsl) | [Lenticular view-selector sheet](optics/lib/02_lenticular_view_selector_sheet.glsl) | [Ruled diffraction grating](optics/lib/03_ruled_diffraction_grating.glsl) |
| :---: | :---: | :---: |
| [![Fresnel lens grooves render](previews/optics/01_fresnel_lens_grooves.jpg)](optics/lib/01_fresnel_lens_grooves.glsl) | [![Lenticular view-selector sheet render](previews/optics/02_lenticular_view_selector_sheet.jpg)](optics/lib/02_lenticular_view_selector_sheet.glsl) | [![Ruled diffraction grating render](previews/optics/03_ruled_diffraction_grating.jpg)](optics/lib/03_ruled_diffraction_grating.glsl) |
| **[Corner-cube retroreflector](optics/lib/04_corner_cube_retroreflector.glsl)** | **[Frosted transmissive diffuser](optics/lib/05_frosted_transmissive_diffuser.glsl)** | **[Stress fringes between crossed polarizers](optics/lib/06_stress_fringes_between_crossed_polarizers.glsl)** |
| [![Corner-cube retroreflector render](previews/optics/04_corner_cube_retroreflector.jpg)](optics/lib/04_corner_cube_retroreflector.glsl) | [![Frosted transmissive diffuser render](previews/optics/05_frosted_transmissive_diffuser.jpg)](optics/lib/05_frosted_transmissive_diffuser.glsl) | [![Stress fringes between crossed polarizers render](previews/optics/06_stress_fringes_between_crossed_polarizers.jpg)](optics/lib/06_stress_fringes_between_crossed_polarizers.glsl) |
| **[Calcite double imaging](optics/lib/07_calcite_double_imaging.glsl)** | **[Graded-index rod lens](optics/lib/08_graded_index_rod_lens.glsl)** | **[Privacy microlouver film](optics/lib/09_privacy_microlouver_film.glsl)** |
| [![Calcite double imaging render](previews/optics/07_calcite_double_imaging.jpg)](optics/lib/07_calcite_double_imaging.glsl) | [![Graded-index rod lens render](previews/optics/08_graded_index_rod_lens.jpg)](optics/lib/08_graded_index_rod_lens.glsl) | [![Privacy microlouver film render](previews/optics/09_privacy_microlouver_film.jpg)](optics/lib/09_privacy_microlouver_film.glsl) |
| **[Cylindrical anamorphic lens](optics/lib/10_cylindrical_anamorphic_lens.glsl)** | **[Overlapping blades of a variable iris](optics/lib/11_overlapping_blades_of_a_variable_iris.glsl)** |  |
| [![Cylindrical anamorphic lens render](previews/optics/10_cylindrical_anamorphic_lens.jpg)](optics/lib/10_cylindrical_anamorphic_lens.glsl) | [![Overlapping blades of a variable iris render](previews/optics/11_overlapping_blades_of_a_variable_iris.jpg)](optics/lib/11_overlapping_blades_of_a_variable_iris.glsl) |  |

## Local deformation

| [Hose kink with a collapsing bore](deformation/lib/01_hose_kink_with_a_collapsing_bore.glsl) | [Folding bellows](deformation/lib/02_folding_bellows.glsl) | [Soft contact flattening](deformation/lib/03_soft_contact_flattening.glsl) |
| :---: | :---: | :---: |
| [![Hose kink with a collapsing bore render](previews/deformation/01_hose_kink_with_a_collapsing_bore.jpg)](deformation/lib/01_hose_kink_with_a_collapsing_bore.glsl) | [![Folding bellows render](previews/deformation/02_folding_bellows.jpg)](deformation/lib/02_folding_bellows.glsl) | [![Soft contact flattening render](previews/deformation/03_soft_contact_flattening.jpg)](deformation/lib/03_soft_contact_flattening.glsl) |
| **[Euler buckling thin strip](deformation/lib/04_euler_buckling_thin_strip.glsl)** | **[Crumpled foil developable ridges](deformation/lib/05_crumpled_foil_developable_ridges.glsl)** | **[Tensile necking and Lüders bands](deformation/lib/06_tensile_necking_and_luders_bands.glsl)** |
| [![Euler buckling thin strip render](previews/deformation/04_euler_buckling_thin_strip.jpg)](deformation/lib/04_euler_buckling_thin_strip.glsl) | [![Crumpled foil developable ridges render](previews/deformation/05_crumpled_foil_developable_ridges.jpg)](deformation/lib/05_crumpled_foil_developable_ridges.glsl) | [![Tensile necking and Lüders bands render](previews/deformation/06_tensile_necking_and_luders_bands.jpg)](deformation/lib/06_tensile_necking_and_luders_bands.glsl) |
| **[Tearing membrane crack tip](deformation/lib/07_tearing_membrane_crack_tip.glsl)** | **[Torsion bar shear wrinkles](deformation/lib/08_torsion_bar_shear_wrinkles.glsl)** | **[Hertzian indentation rim pile-up](deformation/lib/09_hertzian_indentation_rim_pileup.glsl)** |
| [![Tearing membrane crack tip render](previews/deformation/07_tearing_membrane_crack_tip.jpg)](deformation/lib/07_tearing_membrane_crack_tip.glsl) | [![Torsion bar shear wrinkles render](previews/deformation/08_torsion_bar_shear_wrinkles.jpg)](deformation/lib/08_torsion_bar_shear_wrinkles.glsl) | [![Hertzian indentation rim pile-up render](previews/deformation/09_hertzian_indentation_rim_pileup.jpg)](deformation/lib/09_hertzian_indentation_rim_pileup.glsl) |
| **[Miura-ori origami tessellation](deformation/lib/10_miura_ori_origami_tessellation.glsl)** |  |  |
| [![Miura-ori origami tessellation render](previews/deformation/10_miura_ori_origami_tessellation.jpg)](deformation/lib/10_miura_ori_origami_tessellation.glsl) |  |  |

## Biological skin and soft tissue

| [Skin microrelief and pores](skin/lib/01_skin_microrelief_and_pores.glsl) | [Knuckle flexion creases](skin/lib/02_knuckle_flexion_creases.glsl) | [Fingernail plate and cuticle](skin/lib/03_fingernail_plate_and_cuticle.glsl) |
| :---: | :---: | :---: |
| [![Skin microrelief and pores render](previews/skin/01_skin_microrelief_and_pores.jpg)](skin/lib/01_skin_microrelief_and_pores.glsl) | [![Knuckle flexion creases render](previews/skin/02_knuckle_flexion_creases.jpg)](skin/lib/02_knuckle_flexion_creases.glsl) | [![Fingernail plate and cuticle render](previews/skin/03_fingernail_plate_and_cuticle.jpg)](skin/lib/03_fingernail_plate_and_cuticle.glsl) |
| **[Goosebumps piloerection](skin/lib/04_goosebumps_piloerection.glsl)** | **[Subdermal veins under thin skin](skin/lib/05_subdermal_veins_under_thin_skin.glsl)** | **[Tooth enamel perikymata and dentin](skin/lib/06_tooth_enamel_perikymata_and_dentin.glsl)** |
| [![Goosebumps piloerection render](previews/skin/04_goosebumps_piloerection.jpg)](skin/lib/04_goosebumps_piloerection.glsl) | [![Subdermal veins under thin skin render](previews/skin/05_subdermal_veins_under_thin_skin.jpg)](skin/lib/05_subdermal_veins_under_thin_skin.glsl) | [![Tooth enamel perikymata and dentin render](previews/skin/06_tooth_enamel_perikymata_and_dentin.jpg)](skin/lib/06_tooth_enamel_perikymata_and_dentin.glsl) |
| **[Trabecular spongy bone cutaway](skin/lib/07_trabecular_spongy_bone_cutaway.glsl)** | **[Wet sweat beads on skin](skin/lib/08_wet_sweat_beads_on_skin.glsl)** | **[Healed scar and callus transition](skin/lib/09_healed_scar_and_callus_transition.glsl)** |
| [![Trabecular spongy bone cutaway render](previews/skin/07_trabecular_spongy_bone_cutaway.jpg)](skin/lib/07_trabecular_spongy_bone_cutaway.glsl) | [![Wet sweat beads on skin render](previews/skin/08_wet_sweat_beads_on_skin.jpg)](skin/lib/08_wet_sweat_beads_on_skin.glsl) | [![Healed scar and callus transition render](previews/skin/09_healed_scar_and_callus_transition.jpg)](skin/lib/09_healed_scar_and_callus_transition.glsl) |
| **[Lip vermilion border and fissures](skin/lib/10_lip_vermilion_border_and_fissures.glsl)** |  |  |
| [![Lip vermilion border and fissures render](previews/skin/10_lip_vermilion_border_and_fissures.jpg)](skin/lib/10_lip_vermilion_border_and_fissures.glsl) |  |  |

## Fired ceramics, glazes, and glass

| [Crazed celadon crackle glaze](ceramics/lib/01_crazed_celadon_crackle_glaze.glsl) | [Tenmoku oil-spot glaze](ceramics/lib/02_tenmoku_oil_spot_glaze.glsl) | [Kintsugi gold lacquer seam](ceramics/lib/03_kintsugi_gold_lacquer_seam.glsl) |
| :---: | :---: | :---: |
| [![Crazed celadon crackle glaze render](previews/ceramics/01_crazed_celadon_crackle_glaze.jpg)](ceramics/lib/01_crazed_celadon_crackle_glaze.glsl) | [![Tenmoku oil-spot glaze render](previews/ceramics/02_tenmoku_oil_spot_glaze.jpg)](ceramics/lib/02_tenmoku_oil_spot_glaze.glsl) | [![Kintsugi gold lacquer seam render](previews/ceramics/03_kintsugi_gold_lacquer_seam.jpg)](ceramics/lib/03_kintsugi_gold_lacquer_seam.glsl) |
| **[Translucent bone china backlit](ceramics/lib/04_translucent_bone_china_backlit.glsl)** | **[Unglazed terracotta with grog](ceramics/lib/05_unglazed_terracotta_with_grog.glsl)** | **[Hand-blown glass seeds and striae](ceramics/lib/06_hand_blown_glass_seeds_and_striae.glsl)** |
| [![Translucent bone china backlit render](previews/ceramics/04_translucent_bone_china_backlit.jpg)](ceramics/lib/04_translucent_bone_china_backlit.glsl) | [![Unglazed terracotta with grog render](previews/ceramics/05_unglazed_terracotta_with_grog.jpg)](ceramics/lib/05_unglazed_terracotta_with_grog.glsl) | [![Hand-blown glass seeds and striae render](previews/ceramics/06_hand_blown_glass_seeds_and_striae.jpg)](ceramics/lib/06_hand_blown_glass_seeds_and_striae.glsl) |
| **[Laminated safety glass spiderweb](ceramics/lib/07_laminated_safety_glass_spiderweb.glsl)** | **[Dichroic kiln-fused glass](ceramics/lib/08_dichroic_kiln_fused_glass.glsl)** | **[Acid-etched frosted glass stencil](ceramics/lib/09_acid_etched_frosted_glass_stencil.glsl)** |
| [![Laminated safety glass spiderweb render](previews/ceramics/07_laminated_safety_glass_spiderweb.jpg)](ceramics/lib/07_laminated_safety_glass_spiderweb.glsl) | [![Dichroic kiln-fused glass render](previews/ceramics/08_dichroic_kiln_fused_glass.jpg)](ceramics/lib/08_dichroic_kiln_fused_glass.glsl) | [![Acid-etched frosted glass stencil render](previews/ceramics/09_acid_etched_frosted_glass_stencil.jpg)](ceramics/lib/09_acid_etched_frosted_glass_stencil.glsl) |
| **[Ash glaze drip over raw clay](ceramics/lib/10_ash_glaze_drip_over_raw_clay.glsl)** |  |  |
| [![Ash glaze drip over raw clay render](previews/ceramics/10_ash_glaze_drip_over_raw_clay.jpg)](ceramics/lib/10_ash_glaze_drip_over_raw_clay.glsl) |  |  |

## Food and culinary microstructures

| [Sourdough open crumb alveoli](food/lib/01_sourdough_open_crumb_alveoli.glsl) | [Laminated croissant pastry layers](food/lib/02_laminated_croissant_pastry_layers.glsl) | [Marbled beef muscle and fat](food/lib/03_marbled_beef_muscle_and_fat.glsl) |
| :---: | :---: | :---: |
| [![Sourdough open crumb alveoli render](previews/food/01_sourdough_open_crumb_alveoli.jpg)](food/lib/01_sourdough_open_crumb_alveoli.glsl) | [![Laminated croissant pastry layers render](previews/food/02_laminated_croissant_pastry_layers.jpg)](food/lib/02_laminated_croissant_pastry_layers.glsl) | [![Marbled beef muscle and fat render](previews/food/03_marbled_beef_muscle_and_fat.jpg)](food/lib/03_marbled_beef_muscle_and_fat.glsl) |
| **[Tempered chocolate snap fracture](food/lib/04_tempered_chocolate_snap_fracture.glsl)** | **[Bubbling broiled cheese crust](food/lib/05_bubbling_broiled_cheese_crust.glsl)** | **[Espresso crema and latte art](food/lib/06_espresso_crema_and_latte_art.glsl)** |
| [![Tempered chocolate snap fracture render](previews/food/04_tempered_chocolate_snap_fracture.jpg)](food/lib/04_tempered_chocolate_snap_fracture.glsl) | [![Bubbling broiled cheese crust render](previews/food/05_bubbling_broiled_cheese_crust.jpg)](food/lib/05_bubbling_broiled_cheese_crust.glsl) | [![Espresso crema and latte art render](previews/food/06_espresso_crema_and_latte_art.jpg)](food/lib/06_espresso_crema_and_latte_art.glsl) |
| **[Caramelized creme brulee crack](food/lib/07_caramelized_creme_brulee_crack.glsl)** | **[Whipped meringue ribbon peaks](food/lib/08_whipped_meringue_ribbon_peaks.glsl)** | **[Crystallized rock candy stick](food/lib/09_crystallized_rock_candy_stick.glsl)** |
| [![Caramelized creme brulee crack render](previews/food/07_caramelized_creme_brulee_crack.jpg)](food/lib/07_caramelized_creme_brulee_crack.glsl) | [![Whipped meringue ribbon peaks render](previews/food/08_whipped_meringue_ribbon_peaks.jpg)](food/lib/08_whipped_meringue_ribbon_peaks.glsl) | [![Crystallized rock candy stick render](previews/food/09_crystallized_rock_candy_stick.jpg)](food/lib/09_crystallized_rock_candy_stick.glsl) |
| **[Deep fried blistered batter](food/lib/10_deep_fried_blistered_batter.glsl)** |  |  |
| [![Deep fried blistered batter render](previews/food/10_deep_fried_blistered_batter.jpg)](food/lib/10_deep_fried_blistered_batter.glsl) |  |  |

## Granular media, powders, and soils

| [Dry sand avalanche and repose](granular/lib/01_dry_sand_avalanche_and_repose.glsl) | [Wet-to-dry sand capillary fringe](granular/lib/02_wet_to_dry_sand_capillary_fringe.glsl) | [Sorted shingle and pebble bed](granular/lib/03_sorted_shingle_and_pebble_bed.glsl) |
| :---: | :---: | :---: |
| [![Dry sand avalanche and repose render](previews/granular/01_dry_sand_avalanche_and_repose.jpg)](granular/lib/01_dry_sand_avalanche_and_repose.glsl) | [![Wet-to-dry sand capillary fringe render](previews/granular/02_wet_to_dry_sand_capillary_fringe.jpg)](granular/lib/02_wet_to_dry_sand_capillary_fringe.glsl) | [![Sorted shingle and pebble bed render](previews/granular/03_sorted_shingle_and_pebble_bed.jpg)](granular/lib/03_sorted_shingle_and_pebble_bed.glsl) |
| **[Impact crater in flour powder](granular/lib/04_impact_crater_in_flour_powder.glsl)** | **[Soil horizon profile cutaway](granular/lib/05_soil_horizon_profile_cutaway.glsl)** | **[Glowing ash and charcoal bed](granular/lib/06_glowing_ash_and_charcoal_bed.glsl)** |
| [![Impact crater in flour powder render](previews/granular/04_impact_crater_in_flour_powder.jpg)](granular/lib/04_impact_crater_in_flour_powder.glsl) | [![Soil horizon profile cutaway render](previews/granular/05_soil_horizon_profile_cutaway.jpg)](granular/lib/05_soil_horizon_profile_cutaway.glsl) | [![Glowing ash and charcoal bed render](previews/granular/06_glowing_ash_and_charcoal_bed.jpg)](granular/lib/06_glowing_ash_and_charcoal_bed.glsl) |
| **[Coarse sea salt hopper flakes](granular/lib/07_coarse_sea_salt_hopper_flakes.glsl)** | **[Roasted coffee grounds heap](granular/lib/08_roasted_coffee_grounds_heap.glsl)** | **[Wind-sorted ripple crests](granular/lib/09_wind_sorted_ripple_crests.glsl)** |
| [![Coarse sea salt hopper flakes render](previews/granular/07_coarse_sea_salt_hopper_flakes.jpg)](granular/lib/07_coarse_sea_salt_hopper_flakes.glsl) | [![Roasted coffee grounds heap render](previews/granular/08_roasted_coffee_grounds_heap.jpg)](granular/lib/08_roasted_coffee_grounds_heap.glsl) | [![Wind-sorted ripple crests render](previews/granular/09_wind_sorted_ripple_crests.jpg)](granular/lib/09_wind_sorted_ripple_crests.glsl) |
| **[Crumbling dried clay clods](granular/lib/10_crumbling_dried_clay_clods.glsl)** |  |  |
| [![Crumbling dried clay clods render](previews/granular/10_crumbling_dried_clay_clods.jpg)](granular/lib/10_crumbling_dried_clay_clods.glsl) |  |  |

## Combustion, plasma, and thermal phenomena

| [Pahoehoe lava crust folding](thermal/lib/01_pahoehoe_lava_crust_folding.glsl) | [Steel heat-tempering oxide band](thermal/lib/02_steel_heat_tempering_oxide_band.glsl) | [Lichtenberg electrical breakdown](thermal/lib/03_lichtenberg_electrical_breakdown.glsl) |
| :---: | :---: | :---: |
| [![Pahoehoe lava crust folding render](previews/thermal/01_pahoehoe_lava_crust_folding.jpg)](thermal/lib/01_pahoehoe_lava_crust_folding.glsl) | [![Steel heat-tempering oxide band render](previews/thermal/02_steel_heat_tempering_oxide_band.jpg)](thermal/lib/02_steel_heat_tempering_oxide_band.glsl) | [![Lichtenberg electrical breakdown render](previews/thermal/03_lichtenberg_electrical_breakdown.jpg)](thermal/lib/03_lichtenberg_electrical_breakdown.glsl) |
| **[Laminar to turbulent candle flame](thermal/lib/04_laminar_to_turbulent_candle_flame.glsl)** | **[Jacob's ladder plasma arc](thermal/lib/05_jacobs_ladder_plasma_arc.glsl)** | **[Cooling blackbody ember cracks](thermal/lib/06_cooling_blackbody_ember_cracks.glsl)** |
| [![Laminar to turbulent candle flame render](previews/thermal/04_laminar_to_turbulent_candle_flame.jpg)](thermal/lib/04_laminar_to_turbulent_candle_flame.glsl) | [![Jacob's ladder plasma arc render](previews/thermal/05_jacobs_ladder_plasma_arc.jpg)](thermal/lib/05_jacobs_ladder_plasma_arc.glsl) | [![Cooling blackbody ember cracks render](previews/thermal/06_cooling_blackbody_ember_cracks.jpg)](thermal/lib/06_cooling_blackbody_ember_cracks.glsl) |
| **[Thermal schlieren mirage plume](thermal/lib/07_thermal_schlieren_mirage_plume.glsl)** | **[Incandescent coiled tungsten filament](thermal/lib/08_incandescent_coiled_tungsten_filament.glsl)** | **[Welding arc and molten slag pool](thermal/lib/09_welding_arc_and_molten_slag_pool.glsl)** |
| [![Thermal schlieren mirage plume render](previews/thermal/07_thermal_schlieren_mirage_plume.jpg)](thermal/lib/07_thermal_schlieren_mirage_plume.glsl) | [![Incandescent coiled tungsten filament render](previews/thermal/08_incandescent_coiled_tungsten_filament.jpg)](thermal/lib/08_incandescent_coiled_tungsten_filament.glsl) | [![Welding arc and molten slag pool render](previews/thermal/09_welding_arc_and_molten_slag_pool.jpg)](thermal/lib/09_welding_arc_and_molten_slag_pool.glsl) |
| **[Corona discharge on high-voltage tip](thermal/lib/10_corona_discharge_on_high_voltage_tip.glsl)** |  |  |
| [![Corona discharge on high-voltage tip render](previews/thermal/10_corona_discharge_on_high_voltage_tip.jpg)](thermal/lib/10_corona_discharge_on_high_voltage_tip.glsl) |  |  |

## Metallurgy and industrial finishes

| [Radial-turned brushed aluminum](metals/lib/01_radial_turned_brushed_aluminum.glsl) | [Galvanized zinc spangle](metals/lib/02_galvanized_zinc_spangle.glsl) | [Metallic-flake clearcoat car paint](metals/lib/03_metallic_flake_clearcoat_car_paint.glsl) |
| :---: | :---: | :---: |
| [![Radial-turned brushed aluminum render](previews/metals/01_radial_turned_brushed_aluminum.jpg)](metals/lib/01_radial_turned_brushed_aluminum.glsl) | [![Galvanized zinc spangle render](previews/metals/02_galvanized_zinc_spangle.jpg)](metals/lib/02_galvanized_zinc_spangle.glsl) | [![Metallic-flake clearcoat car paint render](previews/metals/03_metallic_flake_clearcoat_car_paint.jpg)](metals/lib/03_metallic_flake_clearcoat_car_paint.glsl) |
| **[Anodized titanium interference finish](metals/lib/04_anodized_titanium_interference_finish.glsl)** | **[Sand-cast iron stipple and parting line](metals/lib/05_sand_cast_iron_stipple_and_parting_line.glsl)** | **[Powder-coat orange peel texture](metals/lib/06_powder_coat_orange_peel_texture.glsl)** |
| [![Anodized titanium interference finish render](previews/metals/04_anodized_titanium_interference_finish.jpg)](metals/lib/04_anodized_titanium_interference_finish.glsl) | [![Sand-cast iron stipple and parting line render](previews/metals/05_sand_cast_iron_stipple_and_parting_line.jpg)](metals/lib/05_sand_cast_iron_stipple_and_parting_line.glsl) | [![Powder-coat orange peel texture render](previews/metals/06_powder_coat_orange_peel_texture.jpg)](metals/lib/06_powder_coat_orange_peel_texture.glsl) |
| **[Engine-turned perlage guilloché](metals/lib/07_engine_turned_perlon_guilloche.glsl)** | **[Electroplated chrome blistering](metals/lib/08_electroplated_chrome_blistering.glsl)** | **[Case-hardened color bluing](metals/lib/09_case_hardened_color_bluing.glsl)** |
| [![Engine-turned perlage guilloché render](previews/metals/07_engine_turned_perlon_guilloche.jpg)](metals/lib/07_engine_turned_perlon_guilloche.glsl) | [![Electroplated chrome blistering render](previews/metals/08_electroplated_chrome_blistering.jpg)](metals/lib/08_electroplated_chrome_blistering.glsl) | [![Case-hardened color bluing render](previews/metals/09_case_hardened_color_bluing.jpg)](metals/lib/09_case_hardened_color_bluing.glsl) |
| **[Lead-free solder fillet and flux](metals/lib/10_lead_free_solder_fillet_and_flux.glsl)** |  |  |
| [![Lead-free solder fillet and flux render](previews/metals/10_lead_free_solder_fillet_and_flux.jpg)](metals/lib/10_lead_free_solder_fillet_and_flux.glsl) |  |  |

## Foams, emulsions, and porous solids

| [Soap suds Plateau borders](foams/lib/01_soap_suds_plateau_borders.glsl) | [Breaking sea-foam lace web](foams/lib/02_breaking_sea_foam_lace_web.glsl) | [Open-cell polyurethane sponge](foams/lib/03_open_cell_polyurethane_sponge.glsl) |
| :---: | :---: | :---: |
| [![Soap suds Plateau borders render](previews/foams/01_soap_suds_plateau_borders.jpg)](foams/lib/01_soap_suds_plateau_borders.glsl) | [![Breaking sea-foam lace web render](previews/foams/02_breaking_sea_foam_lace_web.jpg)](foams/lib/02_breaking_sea_foam_lace_web.glsl) | [![Open-cell polyurethane sponge render](previews/foams/03_open_cell_polyurethane_sponge.jpg)](foams/lib/03_open_cell_polyurethane_sponge.glsl) |
| **[Volcanic pumice vesicles](foams/lib/04_volcanic_pumice_vesicles.glsl)** | **[Natural cork lenticels and cells](foams/lib/05_natural_cork_lenticels_and_cells.glsl)** | **[Silica aerogel Rayleigh haze](foams/lib/06_silica_aerogel_rayleigh_haze.glsl)** |
| [![Volcanic pumice vesicles render](previews/foams/04_volcanic_pumice_vesicles.jpg)](foams/lib/04_volcanic_pumice_vesicles.glsl) | [![Natural cork lenticels and cells render](previews/foams/05_natural_cork_lenticels_and_cells.jpg)](foams/lib/05_natural_cork_lenticels_and_cells.glsl) | [![Silica aerogel Rayleigh haze render](previews/foams/06_silica_aerogel_rayleigh_haze.jpg)](foams/lib/06_silica_aerogel_rayleigh_haze.glsl) |
| **[Polystyrene expanded bead foam](foams/lib/07_polystyrene_expanded_bead_foam.glsl)** | **[Oil-in-water emulsion droplets](foams/lib/08_oil_in_water_emulsion_droplets.glsl)** | **[Acoustic wedge micro-foam](foams/lib/09_acoustic_wedge_micro_foam.glsl)** |
| [![Polystyrene expanded bead foam render](previews/foams/07_polystyrene_expanded_bead_foam.jpg)](foams/lib/07_polystyrene_expanded_bead_foam.glsl) | [![Oil-in-water emulsion droplets render](previews/foams/08_oil_in_water_emulsion_droplets.jpg)](foams/lib/08_oil_in_water_emulsion_droplets.glsl) | [![Acoustic wedge micro-foam render](previews/foams/09_acoustic_wedge_micro_foam.jpg)](foams/lib/09_acoustic_wedge_micro_foam.glsl) |
| **[Cappuccino microfoam drainage](foams/lib/10_cappuccino_microfoam_drainage.glsl)** |  |  |
| [![Cappuccino microfoam drainage render](previews/foams/10_cappuccino_microfoam_drainage.jpg)](foams/lib/10_cappuccino_microfoam_drainage.glsl) |  |  |

## Electronics, microfabrication, and displays

| [RGB OLED PenTile subpixel matrix](electronics/lib/01_rgb_oled_pentile_subpixel_matrix.glsl) | [CRT aperture-grille phosphor stripes](electronics/lib/02_crt_aperture_grille_phosphor_stripes.glsl) | [PCB solder mask and copper traces](electronics/lib/03_pcb_solder_mask_and_copper_traces.glsl) |
| :---: | :---: | :---: |
| [![RGB OLED PenTile subpixel matrix render](previews/electronics/01_rgb_oled_pentile_subpixel_matrix.jpg)](electronics/lib/01_rgb_oled_pentile_subpixel_matrix.glsl) | [![CRT aperture-grille phosphor stripes render](previews/electronics/02_crt_aperture_grille_phosphor_stripes.jpg)](electronics/lib/02_crt_aperture_grille_phosphor_stripes.glsl) | [![PCB solder mask and copper traces render](previews/electronics/03_pcb_solder_mask_and_copper_traces.jpg)](electronics/lib/03_pcb_solder_mask_and_copper_traces.glsl) |
| **[Silicon wafer die diffraction](electronics/lib/04_silicon_wafer_die_diffraction.glsl)** | **[E-ink microcapsule stipple](electronics/lib/05_e_ink_microcapsule_stipple.glsl)** | **[Nixie tube stacked cathode glow](electronics/lib/06_nixie_tube_stacked_cathode_glow.glsl)** |
| [![Silicon wafer die diffraction render](previews/electronics/04_silicon_wafer_die_diffraction.jpg)](electronics/lib/04_silicon_wafer_die_diffraction.glsl) | [![E-ink microcapsule stipple render](previews/electronics/05_e_ink_microcapsule_stipple.jpg)](electronics/lib/05_e_ink_microcapsule_stipple.glsl) | [![Nixie tube stacked cathode glow render](previews/electronics/06_nixie_tube_stacked_cathode_glow.jpg)](electronics/lib/06_nixie_tube_stacked_cathode_glow.glsl) |
| **[Monocrystalline solar cell grid](electronics/lib/07_monocrystalline_solar_cell_grid.glsl)** | **[Braided tinned-copper shielding](electronics/lib/08_braided_tinned_copper_shielding.glsl)** | **[VFD vacuum fluorescent segments](electronics/lib/09_vfd_vacuum_fluorescent_segments.glsl)** |
| [![Monocrystalline solar cell grid render](previews/electronics/07_monocrystalline_solar_cell_grid.jpg)](electronics/lib/07_monocrystalline_solar_cell_grid.glsl) | [![Braided tinned-copper shielding render](previews/electronics/08_braided_tinned_copper_shielding.jpg)](electronics/lib/08_braided_tinned_copper_shielding.glsl) | [![VFD vacuum fluorescent segments render](previews/electronics/09_vfd_vacuum_fluorescent_segments.jpg)](electronics/lib/09_vfd_vacuum_fluorescent_segments.glsl) |
| **[Fiber-optic faceplate bundle](electronics/lib/10_fiber_optic_faceplate_bundle.glsl)** |  |  |
| [![Fiber-optic faceplate bundle render](previews/electronics/10_fiber_optic_faceplate_bundle.jpg)](electronics/lib/10_fiber_optic_faceplate_bundle.glsl) |  |  |

## Fungi, mosses, marine life, and biofilms

| [Morel mushroom honeycomb cap](fungi_marine/lib/01_morel_mushroom_honeycomb_cap.glsl) | [Turkey-tail bracket fungi](fungi_marine/lib/02_turkey_tail_bracket_fungi.glsl) | [Physarum slime mold vein network](fungi_marine/lib/03_physarum_slime_mold_vein_network.glsl) |
| :---: | :---: | :---: |
| [![Morel mushroom honeycomb cap render](previews/fungi_marine/01_morel_mushroom_honeycomb_cap.jpg)](fungi_marine/lib/01_morel_mushroom_honeycomb_cap.glsl) | [![Turkey-tail bracket fungi render](previews/fungi_marine/02_turkey_tail_bracket_fungi.jpg)](fungi_marine/lib/02_turkey_tail_bracket_fungi.glsl) | [![Physarum slime mold vein network render](previews/fungi_marine/03_physarum_slime_mold_vein_network.jpg)](fungi_marine/lib/03_physarum_slime_mold_vein_network.glsl) |
| **[Sphagnum moss star carpet](fungi_marine/lib/04_sphagnum_moss_star_carpet.glsl)** | **[Acorn barnacle cluster](fungi_marine/lib/05_acorn_barnacle_cluster.glsl)** | **[Translucent moon jellyfish bell](fungi_marine/lib/06_translucent_moon_jellyfish_bell.glsl)** |
| [![Sphagnum moss star carpet render](previews/fungi_marine/04_sphagnum_moss_star_carpet.jpg)](fungi_marine/lib/04_sphagnum_moss_star_carpet.glsl) | [![Acorn barnacle cluster render](previews/fungi_marine/05_acorn_barnacle_cluster.jpg)](fungi_marine/lib/05_acorn_barnacle_cluster.glsl) | [![Translucent moon jellyfish bell render](previews/fungi_marine/06_translucent_moon_jellyfish_bell.jpg)](fungi_marine/lib/06_translucent_moon_jellyfish_bell.glsl) |
| **[Sea anemone tentacle crown](fungi_marine/lib/07_sea_anemone_tentacle_crown.glsl)** | **[Bath sponge oscula canals](fungi_marine/lib/08_bath_sponge_oscula_canals.glsl)** | **[Iridescent wet algal biofilm](fungi_marine/lib/09_iridescent_wet_algal_biofilm.glsl)** |
| [![Sea anemone tentacle crown render](previews/fungi_marine/07_sea_anemone_tentacle_crown.jpg)](fungi_marine/lib/07_sea_anemone_tentacle_crown.glsl) | [![Bath sponge oscula canals render](previews/fungi_marine/08_bath_sponge_oscula_canals.jpg)](fungi_marine/lib/08_bath_sponge_oscula_canals.glsl) | [![Iridescent wet algal biofilm render](previews/fungi_marine/09_iridescent_wet_algal_biofilm.jpg)](fungi_marine/lib/09_iridescent_wet_algal_biofilm.glsl) |
| **[Bioluminescent mycelial rhizomorphs](fungi_marine/lib/10_bioluminescent_mycelial_rhizomorphs.glsl)** |  |  |
| [![Bioluminescent mycelial rhizomorphs render](previews/fungi_marine/10_bioluminescent_mycelial_rhizomorphs.jpg)](fungi_marine/lib/10_bioluminescent_mycelial_rhizomorphs.glsl) |  |  |

## Urban paving and architectural finishes

| [Asphalt aggregate and tar crack](urban/lib/01_asphalt_aggregate_and_tar_crack.glsl) | [Board-formed architectural concrete](urban/lib/02_board_formed_architectural_concrete.glsl) | [Retroreflective road paint beads](urban/lib/03_retroreflective_road_paint_beads.glsl) |
| :---: | :---: | :---: |
| [![Asphalt aggregate and tar crack render](previews/urban/01_asphalt_aggregate_and_tar_crack.jpg)](urban/lib/01_asphalt_aggregate_and_tar_crack.glsl) | [![Board-formed architectural concrete render](previews/urban/02_board_formed_architectural_concrete.jpg)](urban/lib/02_board_formed_architectural_concrete.glsl) | [![Retroreflective road paint beads render](previews/urban/03_retroreflective_road_paint_beads.jpg)](urban/lib/03_retroreflective_road_paint_beads.glsl) |
| **[Wet asphalt puddle and oil slick](urban/lib/04_wet_asphalt_puddle_and_oil_slick.glsl)** | **[Flaking lime plaster over lath](urban/lib/05_flaking_lime_plaster_over_lath.glsl)** | **[Exposed aggregate sidewalk slab](urban/lib/06_exposed_aggregate_sidewalk_slab.glsl)** |
| [![Wet asphalt puddle and oil slick render](previews/urban/04_wet_asphalt_puddle_and_oil_slick.jpg)](urban/lib/04_wet_asphalt_puddle_and_oil_slick.glsl) | [![Flaking lime plaster over lath render](previews/urban/05_flaking_lime_plaster_over_lath.jpg)](urban/lib/05_flaking_lime_plaster_over_lath.glsl) | [![Exposed aggregate sidewalk slab render](previews/urban/06_exposed_aggregate_sidewalk_slab.jpg)](urban/lib/06_exposed_aggregate_sidewalk_slab.glsl) |
| **[Tactile paving truncated domes](urban/lib/07_tactile_paving_truncated_domes.glsl)** | **[Cast-iron manhole tread pattern](urban/lib/08_cast_iron_manhole_tread_pattern.glsl)** | **[Weathered terracotta stucco wash](urban/lib/09_weathered_terracotta_stucco_wash.glsl)** |
| [![Tactile paving truncated domes render](previews/urban/07_tactile_paving_truncated_domes.jpg)](urban/lib/07_tactile_paving_truncated_domes.glsl) | [![Cast-iron manhole tread pattern render](previews/urban/08_cast_iron_manhole_tread_pattern.jpg)](urban/lib/08_cast_iron_manhole_tread_pattern.glsl) | [![Weathered terracotta stucco wash render](previews/urban/09_weathered_terracotta_stucco_wash.jpg)](urban/lib/09_weathered_terracotta_stucco_wash.glsl) |
| **[Expansion joint elastomeric sealant](urban/lib/10_expansion_joint_elastomeric_sealant.glsl)** |  |  |
| [![Expansion joint elastomeric sealant render](previews/urban/10_expansion_joint_elastomeric_sealant.jpg)](urban/lib/10_expansion_joint_elastomeric_sealant.glsl) |  |  |

## Consistent-palette game VFX

| [Arcane slash arc](vfx_palette/lib/01_arcane_slash_arc.glsl) | [Arcane shield hex barrier](vfx_palette/lib/02_arcane_shield_hex_barrier.glsl) | [Arcane blink teleport burst](vfx_palette/lib/03_arcane_blink_teleport_burst.glsl) |
| :---: | :---: | :---: |
| [![Arcane slash arc render](previews/vfx_palette/01_arcane_slash_arc.jpg)](vfx_palette/lib/01_arcane_slash_arc.glsl) | [![Arcane shield hex barrier render](previews/vfx_palette/02_arcane_shield_hex_barrier.jpg)](vfx_palette/lib/02_arcane_shield_hex_barrier.glsl) | [![Arcane blink teleport burst render](previews/vfx_palette/03_arcane_blink_teleport_burst.jpg)](vfx_palette/lib/03_arcane_blink_teleport_burst.glsl) |
| **[Arcane ground slam sigil](vfx_palette/lib/04_arcane_ground_slam_sigil.glsl)** | **[Arcane homing orb trail](vfx_palette/lib/05_arcane_homing_orb_trail.glsl)** | **[Arcane channeling beam](vfx_palette/lib/06_arcane_channeling_beam.glsl)** |
| [![Arcane ground slam sigil render](previews/vfx_palette/04_arcane_ground_slam_sigil.jpg)](vfx_palette/lib/04_arcane_ground_slam_sigil.glsl) | [![Arcane homing orb trail render](previews/vfx_palette/05_arcane_homing_orb_trail.jpg)](vfx_palette/lib/05_arcane_homing_orb_trail.glsl) | [![Arcane channeling beam render](previews/vfx_palette/06_arcane_channeling_beam.jpg)](vfx_palette/lib/06_arcane_channeling_beam.glsl) |
| **[Arcane buff aura vortex](vfx_palette/lib/07_arcane_buff_aura_vortex.glsl)** | **[Arcane meteor impact dome](vfx_palette/lib/08_arcane_meteor_impact_dome.glsl)** | **[Arcane chain lightning arc](vfx_palette/lib/09_arcane_chain_lightning_arc.glsl)** |
| [![Arcane buff aura vortex render](previews/vfx_palette/07_arcane_buff_aura_vortex.jpg)](vfx_palette/lib/07_arcane_buff_aura_vortex.glsl) | [![Arcane meteor impact dome render](previews/vfx_palette/08_arcane_meteor_impact_dome.jpg)](vfx_palette/lib/08_arcane_meteor_impact_dome.glsl) | [![Arcane chain lightning arc render](previews/vfx_palette/09_arcane_chain_lightning_arc.jpg)](vfx_palette/lib/09_arcane_chain_lightning_arc.glsl) |
| **[Arcane portal rift vortex](vfx_palette/lib/10_arcane_portal_rift_vortex.glsl)** |  |  |
| [![Arcane portal rift vortex render](previews/vfx_palette/10_arcane_portal_rift_vortex.jpg)](vfx_palette/lib/10_arcane_portal_rift_vortex.glsl) |  |  |

## Stylized multi-color game VFX

| [Crimson oni blade cleave](vfx_stylized/lib/01_crimson_oni_blade_cleave.glsl) | [Emerald venom acid splash](vfx_stylized/lib/02_emerald_venom_acid_splash.glsl) | [Solar gold holy smite pillar](vfx_stylized/lib/03_solar_gold_holy_smite_pillar.glsl) |
| :---: | :---: | :---: |
| [![Crimson oni blade cleave render](previews/vfx_stylized/01_crimson_oni_blade_cleave.jpg)](vfx_stylized/lib/01_crimson_oni_blade_cleave.glsl) | [![Emerald venom acid splash render](previews/vfx_stylized/02_emerald_venom_acid_splash.jpg)](vfx_stylized/lib/02_emerald_venom_acid_splash.glsl) | [![Solar gold holy smite pillar render](previews/vfx_stylized/03_solar_gold_holy_smite_pillar.jpg)](vfx_stylized/lib/03_solar_gold_holy_smite_pillar.glsl) |
| **[Violet void blackhole pull](vfx_stylized/lib/04_violet_void_blackhole_pull.glsl)** | **[Frost teal ice nova spikes](vfx_stylized/lib/05_frost_teal_ice_nova_spikes.glsl)** | **[Amber earth seismic fissure](vfx_stylized/lib/06_amber_earth_seismic_fissure.glsl)** |
| [![Violet void blackhole pull render](previews/vfx_stylized/04_violet_void_blackhole_pull.jpg)](vfx_stylized/lib/04_violet_void_blackhole_pull.glsl) | [![Frost teal ice nova spikes render](previews/vfx_stylized/05_frost_teal_ice_nova_spikes.jpg)](vfx_stylized/lib/05_frost_teal_ice_nova_spikes.glsl) | [![Amber earth seismic fissure render](previews/vfx_stylized/06_amber_earth_seismic_fissure.jpg)](vfx_stylized/lib/06_amber_earth_seismic_fissure.glsl) |
| **[Sakura pink healing blossom](vfx_stylized/lib/07_sakura_pink_healing_blossom.glsl)** | **[Neon magenta plasma grenade](vfx_stylized/lib/08_neon_magenta_plasma_grenade.glsl)** | **[Jade wind tornado ribbons](vfx_stylized/lib/09_jade_wind_tornado_ribbons.glsl)** |
| [![Sakura pink healing blossom render](previews/vfx_stylized/07_sakura_pink_healing_blossom.jpg)](vfx_stylized/lib/07_sakura_pink_healing_blossom.glsl) | [![Neon magenta plasma grenade render](previews/vfx_stylized/08_neon_magenta_plasma_grenade.jpg)](vfx_stylized/lib/08_neon_magenta_plasma_grenade.glsl) | [![Jade wind tornado ribbons render](previews/vfx_stylized/09_jade_wind_tornado_ribbons.jpg)](vfx_stylized/lib/09_jade_wind_tornado_ribbons.glsl) |
| **[Indigo shadow smoke decoy](vfx_stylized/lib/10_indigo_shadow_smoke_decoy.glsl)** |  |  |
| [![Indigo shadow smoke decoy render](previews/vfx_stylized/10_indigo_shadow_smoke_decoy.jpg)](vfx_stylized/lib/10_indigo_shadow_smoke_decoy.glsl) |  |  |

## Realistic physically-based VFX

| [Fuel-air fireball explosion](vfx_realistic/lib/01_fuel_air_fireball_explosion.glsl) | [Muzzle flash supersonic blast](vfx_realistic/lib/02_muzzle_flash_supersonic_blast.glsl) | [C4 shockwave condensation dome](vfx_realistic/lib/03_c4_shockwave_condensation_dome.glsl) |
| :---: | :---: | :---: |
| [![Fuel-air fireball explosion render](previews/vfx_realistic/01_fuel_air_fireball_explosion.jpg)](vfx_realistic/lib/01_fuel_air_fireball_explosion.glsl) | [![Muzzle flash supersonic blast render](previews/vfx_realistic/02_muzzle_flash_supersonic_blast.jpg)](vfx_realistic/lib/02_muzzle_flash_supersonic_blast.glsl) | [![C4 shockwave condensation dome render](previews/vfx_realistic/03_c4_shockwave_condensation_dome.jpg)](vfx_realistic/lib/03_c4_shockwave_condensation_dome.glsl) |
| **[Napalm ground fire wall](vfx_realistic/lib/04_napalm_ground_fire_wall.glsl)** | **[Smoke grenade volumetric plume](vfx_realistic/lib/05_smoke_grenade_volumetric_plume.glsl)** | **[Thermite molten spark shower](vfx_realistic/lib/06_thermite_molten_spark_shower.glsl)** |
| [![Napalm ground fire wall render](previews/vfx_realistic/04_napalm_ground_fire_wall.jpg)](vfx_realistic/lib/04_napalm_ground_fire_wall.glsl) | [![Smoke grenade volumetric plume render](previews/vfx_realistic/05_smoke_grenade_volumetric_plume.jpg)](vfx_realistic/lib/05_smoke_grenade_volumetric_plume.glsl) | [![Thermite molten spark shower render](previews/vfx_realistic/06_thermite_molten_spark_shower.jpg)](vfx_realistic/lib/06_thermite_molten_spark_shower.glsl) |
| **[Artillery dirt geyser impact](vfx_realistic/lib/07_artillery_dirt_geyser_impact.glsl)** | **[Underwater depth charge plume](vfx_realistic/lib/08_underwater_depth_charge_plume.glsl)** | **[Jet afterburner Mach diamonds](vfx_realistic/lib/09_jet_afterburner_mach_diamonds.glsl)** |
| [![Artillery dirt geyser impact render](previews/vfx_realistic/07_artillery_dirt_geyser_impact.jpg)](vfx_realistic/lib/07_artillery_dirt_geyser_impact.glsl) | [![Underwater depth charge plume render](previews/vfx_realistic/08_underwater_depth_charge_plume.jpg)](vfx_realistic/lib/08_underwater_depth_charge_plume.glsl) | [![Jet afterburner Mach diamonds render](previews/vfx_realistic/09_jet_afterburner_mach_diamonds.jpg)](vfx_realistic/lib/09_jet_afterburner_mach_diamonds.glsl) |
| **[Phosphorus airburst tendrils](vfx_realistic/lib/10_phosphorus_airburst_tendrils.glsl)** |  |  |
| [![Phosphorus airburst tendrils render](previews/vfx_realistic/10_phosphorus_airburst_tendrils.jpg)](vfx_realistic/lib/10_phosphorus_airburst_tendrils.glsl) |  |  |

## Choreographed animated game VFX

| [Charge-and-release energy nova](vfx_animated/lib/01_charge_and_release_energy_nova.glsl) | [Orbiting elemental trinity rings](vfx_animated/lib/02_orbiting_elemental_trinity_rings.glsl) | [Propagating flame wave corridor](vfx_animated/lib/03_propagating_flame_wave_corridor.glsl) |
| :---: | :---: | :---: |
| [![Charge-and-release energy nova render](previews/vfx_animated/01_charge_and_release_energy_nova.jpg)](vfx_animated/lib/01_charge_and_release_energy_nova.glsl) | [![Orbiting elemental trinity rings render](previews/vfx_animated/02_orbiting_elemental_trinity_rings.jpg)](vfx_animated/lib/02_orbiting_elemental_trinity_rings.glsl) | [![Propagating flame wave corridor render](previews/vfx_animated/03_propagating_flame_wave_corridor.jpg)](vfx_animated/lib/03_propagating_flame_wave_corridor.glsl) |
| **[Breathing nebula magic sphere](vfx_animated/lib/04_breathing_nebula_magic_sphere.glsl)** | **[Rapid combo slash flurry](vfx_animated/lib/05_rapid_combo_slash_flurry.glsl)** | **[Rising phoenix wing flare](vfx_animated/lib/06_rising_phoenix_wing_flare.glsl)** |
| [![Breathing nebula magic sphere render](previews/vfx_animated/04_breathing_nebula_magic_sphere.jpg)](vfx_animated/lib/04_breathing_nebula_magic_sphere.glsl) | [![Rapid combo slash flurry render](previews/vfx_animated/05_rapid_combo_slash_flurry.jpg)](vfx_animated/lib/05_rapid_combo_slash_flurry.glsl) | [![Rising phoenix wing flare render](previews/vfx_animated/06_rising_phoenix_wing_flare.jpg)](vfx_animated/lib/06_rising_phoenix_wing_flare.glsl) |
| **[Pulsing EMP electromagnetic grid](vfx_animated/lib/07_pulsing_emp_electromagnetic_grid.glsl)** | **[Spiraling water dragon vortex](vfx_animated/lib/08_spiraling_water_dragon_vortex.glsl)** | **[Morphing liquid mercury singularity](vfx_animated/lib/09_morphing_liquid_mercury_singularity.glsl)** |
| [![Pulsing EMP electromagnetic grid render](previews/vfx_animated/07_pulsing_emp_electromagnetic_grid.jpg)](vfx_animated/lib/07_pulsing_emp_electromagnetic_grid.glsl) | [![Spiraling water dragon vortex render](previews/vfx_animated/08_spiraling_water_dragon_vortex.jpg)](vfx_animated/lib/08_spiraling_water_dragon_vortex.glsl) | [![Morphing liquid mercury singularity render](previews/vfx_animated/09_morphing_liquid_mercury_singularity.jpg)](vfx_animated/lib/09_morphing_liquid_mercury_singularity.glsl) |
| **[Summoning circle ascension pillar](vfx_animated/lib/10_summoning_circle_ascension_pillar.glsl)** |  |  |
| [![Summoning circle ascension pillar render](previews/vfx_animated/10_summoning_circle_ascension_pillar.jpg)](vfx_animated/lib/10_summoning_circle_ascension_pillar.glsl) |  |  |

[Shader credits](credit.md)
