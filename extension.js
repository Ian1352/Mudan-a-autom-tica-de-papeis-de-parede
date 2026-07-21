import GObject from 'gi://GObject';
import GLib from 'gi://GLib'; // Permite chamar programas do sistema, no caso, o script.py

import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {Extension, gettext as _} from 'resource:///org/gnome/shell/extensions/extension.js';
import {QuickToggle, SystemIndicator} from 'resource:///org/gnome/shell/ui/quickSettings.js';

const ExampleToggle = GObject.registerClass(
class ExampleToggle extends QuickToggle {
    constructor(caminhoDaPasta) {
        super({
            title: _('Ativar troca'),
            iconName: 'media-playback-start-symbolic',
            toggleMode: true,
        });

        // Quando o botão for LIGADO, chama o Python:
        this.connect('notify::checked', () => {
            if (this.checked) {
                // Roda o comando: python3 /caminho da extensao/script.py
                GLib.spawn_command_line_async(`python3 "${caminhoDaPasta}/script.py"`);
            }
        });
    }
  

});

const ExampleIndicator = GObject.registerClass(
class ExampleIndicator extends SystemIndicator {
    constructor(caminhoDaPasta) {
        super();
        this._indicator = this._addIndicator();
        this._indicator.iconName = 'media-playback-start-symbolic';

        const toggle = new ExampleToggle(caminhoDaPasta);
        toggle.bind_property('checked', this._indicator, 'visible', GObject.BindingFlags.SYNC_CREATE);
        this.quickSettingsItems.push(toggle);
    }
});

export default class QuickSettingsExampleExtension extends Extension {
    enable() {
        // Envia o caminho do diretório para sabermos onde o arquivo .py está
        this._indicator = new ExampleIndicator(this.path);
        Main.panel.statusArea.quickSettings.addExternalIndicator(this._indicator);
    }

    disable() {
        this._indicator.quickSettingsItems.forEach(item => item.destroy());
        this._indicator.destroy();
    }
}
