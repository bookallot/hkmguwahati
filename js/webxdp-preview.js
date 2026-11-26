/**
 * Shortcode Preview System JavaScript
 * 
 * @package WebX_Donation_Platform
 * @since 2.0.0
 */

(function ($) {
    'use strict';

    // Main Preview App
    var WebXDPPreview = {
        // State
        currentShortcode: null,
        currentAttributes: {},
        debounceTimer: null,
        currentProductId: null,

        // Initialize
        init: function () {
            // Safety check for localized data
            if (typeof webxdpPreview === 'undefined') {
                console.error('WebXDP Preview: Localized data (webxdpPreview) missing.');
                return;
            }

            this.bindEvents();

            // Only init selects if they exist in the modal
            this.initProductSelects();
        },

        // Bind all events
        bindEvents: function () {
            // Shortcode selection
            $(document).on('click', '.webxdp-shortcode-card', this.handleShortcodeSelect.bind(this));

            // Attribute changes
            $(document).on('change', '#webxdp-attribute-fields input, #webxdp-attribute-fields select', this.handleAttributeChange.bind(this));
            $(document).on('input', '#webxdp-attribute-fields input[type="number"], #webxdp-attribute-fields input[type="text"]', this.handleAttributeInput.bind(this));

            // Reset defaults
            $(document).on('click', '#webxdp-reset-defaults', this.handleResetDefaults.bind(this));

            // Copy shortcode
            $(document).on('click', '#webxdp-copy-shortcode', this.handleCopyShortcode.bind(this));

            // Modal
            $(document).on('click', '.webxdp-preview-trigger', this.openModal.bind(this));
            $(document).on('click', '.webxdp-modal-close, .webxdp-modal-overlay', this.closeModal.bind(this));
            $(document).on('keydown', this.handleKeyDown.bind(this));
        },

        // Initialize Select2 for product selects - scoped to modal
        initProductSelects: function () {
            $('#webxdp-preview-modal .webxdp-product-select').each(function () {
                var $select = $(this);

                // Avoid double initialization or interference with non-preview selects
                if ($select.hasClass('select2-hidden-accessible')) {
                    $select.select2('destroy');
                }

                $select.select2({
                    placeholder: webxdpPreview.i18n.selectProduct,
                    allowClear: true,
                    width: '100%',
                    dropdownParent: $(document.body),
                    ajax: {
                        url: webxdpPreview.ajaxUrl,
                        dataType: 'json',
                        delay: 250,
                        data: function (params) {
                            return {
                                action: 'webxdp_search_products',
                                nonce: webxdpPreview.nonce,
                                search: params.term
                            };
                        },
                        processResults: function (response) {
                            return {
                                results: response.success ? response.data.results : []
                            };
                        },
                        cache: true
                    },
                    minimumInputLength: 0
                });
            });
        },

        // Pre-select product in Select2 dropdown from current context
        preselectProduct: function () {
            if (!this.currentProductId) return;

            var $select = $('#webxdp-preview-modal [name="id"].webxdp-product-select');
            if ($select.length === 0) return;

            // Get product name from the page title or post data
            var productName = $('#title').val() || $('h1.wp-heading-inline').text() || 'Current Product';

            // Create new option and set it
            var newOption = new Option(productName, this.currentProductId, true, true);
            $select.append(newOption).trigger('change');
        },

        // Handle shortcode card selection
        handleShortcodeSelect: function (e) {
            var $card = $(e.currentTarget);
            var shortcodeName = $card.data('shortcode');

            // Update active state
            $('.webxdp-shortcode-card').removeClass('active');
            $card.addClass('active');

            // Store current shortcode
            this.currentShortcode = shortcodeName;
            this.currentAttributes = {};

            // Build attribute fields
            this.buildAttributeFields(shortcodeName);

            // Show attribute section
            $('#webxdp-attribute-section').show();
            $('#webxdp-shortcode-output').show();

            // Initial preview
            this.updatePreview();
        },

        // Build attribute fields for selected shortcode
        buildAttributeFields: function (shortcodeName) {
            var self = this;
            var shortcode = webxdpPreview.shortcodes[shortcodeName];
            if (!shortcode) return;

            var $container = $('#webxdp-attribute-fields');
            $container.empty();

            // Build fields for each attribute
            var keys = Object.keys(shortcode.attributes);
            for (var i = 0; i < keys.length; i++) {
                var key = keys[i];
                var config = shortcode.attributes[key];
                var $field = this.createField(key, config);
                $container.append($field);

                // Set default value or pre-populate from context
                if (key === 'id' && this.currentProductId) {
                    // Pre-populate product ID from current context
                    this.currentAttributes[key] = this.currentProductId;
                } else if (config.default !== undefined) {
                    this.currentAttributes[key] = config.default;
                }
            }

            // Re-initialize Select2 for any new product selects
            this.initProductSelects();

            // If we have a currentProductId, pre-select it in the dropdown
            if (this.currentProductId) {
                this.preselectProduct();
            }

            // Update shortcode display
            this.updateShortcodeDisplay();
        },


        // Create a field element based on type
        createField: function (key, config) {
            var $group = $('<div>', { class: 'webxdp-field-group', 'data-field': key });

            switch (config.type) {
                case 'product_select':
                    $group.append(this.createProductSelect(key, config));
                    break;

                case 'select':
                    $group.append(this.createSelect(key, config));
                    break;

                case 'style_gallery':
                    $group.append(this.createStyleGallery(key, config));
                    break;

                case 'number':
                    $group.append(this.createNumber(key, config));
                    break;

                case 'checkbox':
                    $group.append(this.createCheckbox(key, config));
                    break;

                case 'template_select':
                    $group.append(this.createTemplateSelect(key, config));
                    break;

                case 'text':
                default:
                    $group.append(this.createText(key, config));
                    break;
            }

            // Add description if present
            if (config.description) {
                $group.append($('<p>', { class: 'description', text: config.description }));
            }

            return $group;
        },

        // Create product select field
        createProductSelect: function (key, config) {
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $select = $('<select>', {
                id: 'webxdp-attr-' + key,
                name: key,
                class: 'webxdp-product-select'
            });

            if (!config.required) {
                $select.append($('<option>', { value: '', text: '— ' + webxdpPreview.i18n.selectProduct + ' —' }));
            }

            $wrapper.append($select);
            return $wrapper;
        },

        // Create standard select field
        createSelect: function (key, config) {
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $select = $('<select>', {
                id: 'webxdp-attr-' + key,
                name: key
            });

            var options = config.options;
            var values = Object.keys(options);
            for (var i = 0; i < values.length; i++) {
                var value = values[i];
                var label = options[value];
                var $option = $('<option>', {
                    value: value,
                    text: typeof label === 'object' ? label.label : label
                });
                if (value === String(config.default)) {
                    $option.prop('selected', true);
                }
                $select.append($option);
            }

            $wrapper.append($select);
            return $wrapper;
        },

        // Create style gallery (visual thumbnails)
        createStyleGallery: function (key, config) {
            var self = this;
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $gallery = $('<div>', { class: 'webxdp-style-gallery' });

            var options = config.options;
            var values = Object.keys(options);
            for (var i = 0; i < values.length; i++) {
                (function (value, option) {
                    // Handle both object format {label, icon} and string format
                    var optionLabel = typeof option === 'object' ? option.label : option;
                    var optionIcon = typeof option === 'object' ? option.icon : null;

                    var $item = $('<div>', {
                        class: 'webxdp-style-option' + (value === String(config.default) ? ' active' : ''),
                        'data-value': value
                    });

                    // Thumbnail with dashicon or emoji fallback
                    var $thumb = $('<div>', { class: 'webxdp-style-thumbnail' });
                    if (optionIcon && optionIcon.indexOf('dashicons-') === 0) {
                        // Use dashicon
                        $thumb.html('<span class="dashicons ' + optionIcon + '"></span>');
                    } else {
                        // Fallback to style number
                        $thumb.html('<span class="webxdp-style-number">' + value + '</span>');
                    }
                    $item.append($thumb);

                    // Label
                    $item.append($('<span>', { class: 'webxdp-style-label', text: optionLabel }));

                    // Click handler
                    $item.on('click', function () {
                        $gallery.find('.webxdp-style-option').removeClass('active');
                        $item.addClass('active');
                        self.currentAttributes[key] = value;
                        self.updatePreview();
                        self.updateShortcodeDisplay();
                    });

                    $gallery.append($item);
                })(values[i], options[values[i]]);
            }

            $wrapper.append($gallery);
            return $wrapper;
        },

        // Get icon for style thumbnail
        getStyleIcon: function (type) {
            var icons = {
                'timeline': '⏱️',
                'list': '📋',
                'badges': '🏅',
                'cards': '🎴',
                'table': '📊',
                'minimal': '📝',
                'marquee': '📢'
            };
            return icons[type] || type;
        },

        // Create number input field
        createNumber: function (key, config) {
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $input = $('<input>', {
                type: 'number',
                id: 'webxdp-attr-' + key,
                name: key,
                value: config.default || '',
                min: config.min || 0,
                max: config.max || 999
            });

            $wrapper.append($input);
            return $wrapper;
        },

        // Create checkbox field
        createCheckbox: function (key, config) {
            var $wrapper = $('<div>', { class: 'webxdp-checkbox-field' });

            var $label = $('<label>');
            var $input = $('<input>', {
                type: 'checkbox',
                id: 'webxdp-attr-' + key,
                name: key,
                checked: config.default === true || config.default === 'yes'
            });

            $label.append($input);
            $label.append(document.createTextNode(config.label));
            $wrapper.append($label);

            return $wrapper;
        },

        // Create text input field
        createText: function (key, config) {
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $input = $('<input>', {
                type: 'text',
                id: 'webxdp-attr-' + key,
                name: key,
                value: config.default || '',
                placeholder: config.placeholder || ''
            });

            $wrapper.append($input);
            return $wrapper;
        },

        // Create template select field for document preview
        createTemplateSelect: function (key, config) {
            var self = this;
            var $wrapper = $('<div>');
            $wrapper.append($('<label>', { text: config.label }));

            var $select = $('<select>', {
                id: 'webxdp-attr-' + key,
                name: key,
                class: 'webxdp-template-select'
            });

            // Add placeholder option
            $select.append($('<option>', { value: '', text: '— ' + (webxdpPreview.i18n.selectTemplate || 'Select Template') + ' —' }));

            // Populate with templates from localized data
            if (webxdpPreview.templates && webxdpPreview.templates.length > 0) {
                $.each(webxdpPreview.templates, function (index, template) {
                    var label = template.name + ' (' + template.type + ')';
                    $select.append($('<option>', { value: template.id, text: label }));
                });
            }

            $wrapper.append($select);
            return $wrapper;
        },

        // Handle attribute change (select, checkbox)

        handleAttributeChange: function (e) {
            var $input = $(e.target);
            var name = $input.attr('name');
            var value;

            if ($input.attr('type') === 'checkbox') {
                value = $input.is(':checked');
            } else {
                value = $input.val();
            }


            this.currentAttributes[name] = value;
            this.updatePreview();
            this.updateShortcodeDisplay();
        },

        // Handle attribute input (debounced for text/number)
        handleAttributeInput: function (e) {
            var self = this;
            var $input = $(e.target);
            var name = $input.attr('name');
            var value = $input.val();

            this.currentAttributes[name] = value;

            // Debounce preview update
            clearTimeout(this.debounceTimer);
            this.debounceTimer = setTimeout(function () {
                self.updatePreview();
            }, 300);

            // Update shortcode immediately
            this.updateShortcodeDisplay();
        },

        // Reset to default values
        handleResetDefaults: function () {
            var self = this;
            if (!this.currentShortcode) return;

            var shortcode = webxdpPreview.shortcodes[this.currentShortcode];
            if (!shortcode) return;

            // Reset each field
            var keys = Object.keys(shortcode.attributes);
            for (var i = 0; i < keys.length; i++) {
                var key = keys[i];
                var config = shortcode.attributes[key];
                var $field = $('[name="' + key + '"]');

                if ($field.attr('type') === 'checkbox') {
                    $field.prop('checked', config.default === true || config.default === 'yes');
                } else if ($field.is('select')) {
                    $field.val(config.default).trigger('change');
                } else {
                    $field.val(config.default || '');
                }

                this.currentAttributes[key] = config.default;
            }

            // Reset style gallery
            $('.webxdp-style-gallery').each(function () {
                var $gallery = $(this);
                $gallery.find('.webxdp-style-option').removeClass('active').first().addClass('active');
            });

            this.updatePreview();
            this.updateShortcodeDisplay();
        },

        // Update the live preview using iframe
        updatePreview: function () {
            if (!this.currentShortcode) return;

            var $frame = $('#webxdp-preview-frame');
            var shortcode = webxdpPreview.shortcodes[this.currentShortcode];

            // Check if required product is missing
            if (shortcode && shortcode.requires_product) {
                var productId = this.currentAttributes['id'];
                if (!productId || productId === '' || productId === '0') {
                    $frame.html('<div class="webxdp-preview-placeholder"><span class="dashicons dashicons-warning"></span><p>Please select a product above to see the preview.</p></div>');
                    return;
                }
            }

            // Handle utility preview types differently
            if (shortcode && shortcode.is_utility) {
                this.renderUtilityPreview($frame, shortcode);
                return;
            }

            // Show loading
            $frame.html('<div class="webxdp-preview-loading">' + webxdpPreview.i18n.loading + '</div>');

            // Build iframe URL with attributes as individual query params
            // This avoids btoa/Unicode issues and is cleaner
            var previewUrl = webxdpPreview.siteUrl + '/?webxdp_preview=1&shortcode=' + encodeURIComponent(this.currentShortcode);

            var attKeys = Object.keys(this.currentAttributes);
            for (var j = 0; j < attKeys.length; j++) {
                var k = attKeys[j];
                var v = this.currentAttributes[k];
                if (v !== undefined && v !== null && v !== '') {
                    previewUrl += '&' + encodeURIComponent(k) + '=' + encodeURIComponent(v);
                }
            }

            previewUrl += '&_wpnonce=' + webxdpPreview.nonce;

            // Create iframe for preview (loads full page with all JS/CSS)
            var $iframe = $('<iframe>', {
                src: previewUrl,
                class: 'webxdp-preview-iframe',
                frameborder: '0',
                style: 'width: 100%; min-height: 500px; border: none; background: #fff;'
            });

            $frame.html($iframe);

            // Auto-resize iframe when content loads
            $iframe.on('load', function () {
                try {
                    var iframeBody = this.contentWindow.document.body;
                    var height = iframeBody.scrollHeight + 40;
                    $(this).css('height', height + 'px');
                } catch (e) {
                    // Cross-origin error handling - use default height
                    $(this).css('height', '600px');
                }
            });
        },

        // Render utility preview (Documents, Email) - not shortcode based
        renderUtilityPreview: function ($frame, shortcode) {
            var self = this;

            if (this.currentShortcode === 'webxdp_document_preview') {
                // Document Preview - embed PDF directly in iframe
                var templateId = this.currentAttributes['template_id'];
                if (!templateId) {
                    $frame.html('<div class="webxdp-preview-placeholder"><span class="dashicons dashicons-media-document"></span><p>Select a template above to preview the PDF document.</p></div>');
                } else {
                    // Show loading
                    $frame.html('<div class="webxdp-preview-loading">' + webxdpPreview.i18n.loading + '</div>');

                    // Build PDF preview URL using the correct nonce (webxdp_pdf_preview from DocumentManager)
                    var pdfUrl = webxdpPreview.ajaxUrl + '?action=webxdp_generate_preview&template_id=' + encodeURIComponent(templateId) + '&security=' + webxdpPreview.pdfNonce;

                    // Embed PDF in iframe (PDFs render natively in modern browsers)
                    var $iframe = $('<iframe>', {
                        src: pdfUrl,
                        class: 'webxdp-preview-iframe webxdp-pdf-iframe',
                        frameborder: '0',
                        style: 'width: 100%; min-height: 600px; border: none; background: #f5f5f5;'
                    });

                    $frame.html($iframe);

                    // Add open in new tab button below
                    var $openBtn = $('<div class="webxdp-preview-actions"><a href="' + pdfUrl + '" target="_blank" class="button"><span class="dashicons dashicons-external"></span> Open in New Tab</a></div>');
                    $frame.append($openBtn);
                }
            } else if (this.currentShortcode === 'webxdp_email_preview') {
                // Email Preview - embed directly in iframe
                var emailType = this.currentAttributes['email_type'] || 'customer_completed_order';
                var productId = this.currentAttributes['product_id'] || '';

                // Show loading
                $frame.html('<div class="webxdp-preview-loading">' + webxdpPreview.i18n.loading + '</div>');

                // Build email preview URL
                var emailUrl = webxdpPreview.siteUrl + '/?webxdp_email_preview=1&email_type=' + encodeURIComponent(emailType) + '&product_id=' + productId + '&_wpnonce=' + webxdpPreview.nonce;

                // Embed email in iframe
                var $iframe = $('<iframe>', {
                    src: emailUrl,
                    class: 'webxdp-preview-iframe webxdp-email-iframe',
                    frameborder: '0',
                    style: 'width: 100%; min-height: 600px; border: none; background: #fff;'
                });

                $frame.html($iframe);

                // Add open in new tab button below
                var $openBtn = $('<div class="webxdp-preview-actions"><a href="' + emailUrl + '" target="_blank" class="button"><span class="dashicons dashicons-external"></span> Open in New Tab</a></div>');
                $frame.append($openBtn);
            }
        },



        // Update the shortcode display
        updateShortcodeDisplay: function () {
            if (!this.currentShortcode) return;

            var shortcode_str = '[' + this.currentShortcode;

            var attKeys = Object.keys(this.currentAttributes);
            for (var i = 0; i < attKeys.length; i++) {
                var key = attKeys[i];
                var value = this.currentAttributes[key];

                if (value === '' || value === false || value === 'false' || value === undefined) {
                    continue;
                }

                if (value === true || value === 'true') {
                    value = '1';
                }

                shortcode_str += ' ' + key + '="' + value + '"';
            }

            shortcode_str += ']';

            $('#webxdp-shortcode-code').text(shortcode_str);
        },

        // Copy shortcode to clipboard
        handleCopyShortcode: function () {
            var shortcode = $('#webxdp-shortcode-code').text();
            var $button = $('#webxdp-copy-shortcode');

            // Pure ES5 success handler
            var onSuccess = function () {
                var originalHtml = $button.html();
                $button.addClass('copied').html('<span class="dashicons dashicons-yes"></span> ' + webxdpPreview.i18n.copied);

                setTimeout(function () {
                    $button.removeClass('copied').html(originalHtml);
                }, 2000);
            };

            // Pure ES5 fallback handler
            var onFallback = function () {
                var $temp = $('<textarea>');
                $('body').append($temp);
                $temp.val(shortcode).select();
                document.execCommand('copy');
                $temp.remove();

                $button.addClass('copied');
                setTimeout(function () { $button.removeClass('copied') }, 2000);
            };

            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(shortcode).then(onSuccess).catch(onFallback);
            } else {
                onFallback();
            }
        },

        // Open preview modal
        openModal: function (e) {
            e.preventDefault();
            var productId = $(e.currentTarget).data('product-id');

            $('#webxdp-preview-modal').show();
            $('body').addClass('webxdp-modal-open');

            // Store product ID for pre-population
            if (productId) {
                this.currentProductId = productId;
            }
        },


        // Close preview modal
        closeModal: function () {
            $('#webxdp-preview-modal').hide();
            $('body').removeClass('webxdp-modal-open');
        },

        // Handle keyboard events
        handleKeyDown: function (e) {
            if (e.key === 'Escape' && $('#webxdp-preview-modal').is(':visible')) {
                this.closeModal();
            }
        }
    };

    // Initialize on document ready
    $(document).ready(function () {
        WebXDPPreview.init();
    });

})(jQuery);
