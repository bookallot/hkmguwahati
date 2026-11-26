jQuery( function( $ ) {
    if (!document.querySelector('#webxdp')) return;

	let currentFormData;
    //Send donation selection form
    function webxdp_submit(step) {
        if (check_validity('#webxdp-ajax-send')) {
            $('#webxdp-spinner').show();
            $('#webxdp-ajax-button').hide();
            const form = $("#webxdp-ajax-send");
            const formData = form.serialize();
            $.ajax({
                type: 'POST',
                url: form.attr('action'),
                data: formData
            })
                .done(function( response ) {
                    switch (response.success) {
                        case true:
                            $('.woocommerce-error').remove();
                            $( 'body' ).trigger( 'update_checkout' );
                            //$('.webxdp-button[value=2]').trigger("click");
                            $('#webxdp-ajax-button').show();
                            $('#webxdp-spinner').hide();
                            if (response.recurring) {
                                $('#createaccount').prop("checked", true).trigger('change');
                                $('.create-account:has(#createaccount)').hide();
                            } else {
                                $('.create-account:has(#createaccount)').show();
                            }
                            webxdp_steps(step);
                            break;
                        default:
                            error_message(response.message, response.reload, response.newParams);
                            break;
                    }
                })
                .fail(function() {
                    $('#webxdp-spinner').hide();
                    error_message($('.webxdp-choose-donation').attr('webxdp-error-default'));
                });
        }
    }

	// Return true if the donation form is filled in correctly
	function check_validity(id) {
        const variation = $('#variation_id');
		try {
			return $(id)[0].reportValidity() && (variation.length === 0 || variation.attr("value") != '');
		} catch(err) {
			return false;
		}
	}

    /**
     * Add error message banner to Dom
     * @param message
     * @param reload
     */
    function error_message(message="An unexpected error occurred. Please reload the page and try again. If the problem persists, please contact our support team.", reload=true, newParams= false) {
        if (!reload) {
            $('#webxdp-ajax-button').show();
        }
        if (newParams) {
            alert(message);
            let currentUrl = new URL(window.location.href);
            Object.entries(newParams).forEach(([key, value]) => currentUrl.searchParams.set(key, value));
            window.location.href = currentUrl.toString();
        }
        $('#webxdp-spinner').hide();
        $('#webxdp-ajax-error').remove();
		$('form.checkout.woocommerce-checkout').prepend('<ul class="woocommerce-error" id="webxdp-ajax-error" role="alert"><li></li></ul>');
		$('#webxdp-ajax-error li').text(message);
    }

    /**
     * Handle submit of add to cart form
     */
    $('#webxdp-ajax-send').on('submit', function(e){
		e.preventDefault();
        const serialized = $("#webxdp-ajax-send").serialize();
		if (currentFormData != serialized) {
			currentFormData = serialized;
			webxdp_submit('2');
		} else {
			webxdp_steps(2);
		}
	});

    /**
     * Submit step 1 form automatically for style 3
     */
	let time = 0;
	$( '.webxdp-body > #webxdp-ajax-send' ).on('input blur keyup paste change', function (){
        if (currentFormData != $("#webxdp-ajax-send").serialize()) {
            time++;
            currentFormData = $("#webxdp-ajax-send").serialize();
            setTimeout(function() {
                time--;
                if (time == 0) {
                    webxdp_submit();
                }
            }, 1300);
        }
    });

    /**
     * Handle update of express checkout amount for Stripe Apple/Google Pay & PayPal
     */
	let expresstime = 0;
	let currentprice = 0;
	$( '.webxdp-body' ).on('input blur keyup paste change load', function (){
        const button = document.querySelector('.webxdp-body .single_add_to_cart_button');
        const form = document.querySelector('#webxdp-get-send');
        if (button && form && form.checkValidity()) {
            button.classList.remove('disabled');
        } else if (button) {
            button.classList.add('disabled');
        }
		$('.webxdp-express-amount').val($('#webxdp-donation-amount').val());
        expresstime++;
		setTimeout(function() {
            expresstime--;
			if (expresstime == 0 && currentprice != $('#webxdp-donation-amount').val()) {
				currentprice = $('#webxdp-donation-amount').val();
				$(document.body).trigger('woocommerce_variation_has_changed');
                if (button) {
                    button.classList.toggle('webxdp_price_changed');
                }
			}
		}, 500);
	});

    //Next and back buttons
	let currentStep = 1;
	$('.webxdp-form .webxdp-button, .webxdp-step').click(function (){
		const step = $(this).attr('value');
		if (currentStep != 1) {
            webxdp_steps(step);
        } else if (step != 1) {
            if (!check_validity('#webxdp-ajax-send')) return;
            const ajaxSend = $("#webxdp-ajax-send").serialize();
			if (currentFormData != ajaxSend) {
				currentFormData = ajaxSend;
				webxdp_submit(step);
			} else {
				webxdp_steps(step);
			}
        }
    });

    function webxdp_steps(step){
        const root = $(":root")[0];
        root.style.setProperty('--webxdp-step-2', 'var(--webxdp-main)');
        root.style.setProperty('--webxdp-step-3', 'var(--webxdp-main)');
        switch (step) {
            case '3':
                $("#webxdp-step-2").show();
                $( 'form.checkout' ).find( '.input-text:visible, select:visible, input:checkbox:visible' ).trigger( 'validate' );
                if ($('#webxdp-step-2 .woocommerce-invalid:visible').length > 0) {
                    $('#webxdp-invalid-fields').show();
                    $('#place_order').hide();
                    // Mandatory fields are not filled — stay on step 2
                    return;
                } else {
                    $('#webxdp-invalid-fields').hide();
                    $('#place_order').show();
                }
                root.style.setProperty('--webxdp-step-3', 'var(--webxdp-main-2)');
                break;
            case '2':
                root.style.setProperty('--webxdp-step-2', 'var(--webxdp-main-2)');
                break;
            case '1':
                break;
            default:
                return;
        }
		$('.webxdp-style5-active')?.removeClass('webxdp-style5-active');
		$('#webxdp-style5-step-'+step)?.addClass('webxdp-style5-active');
        $("#webxdp-progress-bar")?.css('width', 33.33*(parseInt(step)-1)+'%');
        $(".webxdp-tab")?.hide();
        $("#webxdp-step-"+step)?.show();
        currentStep = step;
    }

	let express_heading_timeout = 10;
    //initialize WEBXDP in Frontend
    $(document).ready(function webxdp_setup() {
		$('.webxdp-loader')?.hide();
		$('.webx-donation-platform')?.css({"visibility": "visible", "animation-name": "webxdp-appear-animation", "animation-duration": "1s" });
		webxdp_open(false);
		try {
            if ($('#webxdp-donation-amount')?.val() != 0) {
                $( '#webxdp-ajax-send' )?.trigger('change');
            }
			if ($('.webxdp-choose-donation')[0].checkValidity()) {
				currentFormData = $("#webxdp-ajax-send")?.serialize();
				webxdp_submit();
			}
            $('form.woocommerce-checkout select')?.selectWoo();
		} finally {
			$( '#webxdp-ajax-send,.webxdp_options' )?.trigger('change');
			setTimeout(express_checkout_heading, express_heading_timeout);
		}
	});

    /**
     * Show the Express Donation Header when Stripe or PayPal express checkout available
     */
	function express_checkout_heading() {
		if ($('#wc-stripe-payment-request-button')?.children()?.length + $('#ppc-button, #ppc-button-ppcp-gateway')?.children()?.length > 0) {
			$('.webxdp-express-heading')?.show();
		} else if (express_heading_timeout<10000) {
			express_heading_timeout = express_heading_timeout*2;
			setTimeout(express_checkout_heading, express_heading_timeout);
		}
	}

    //Modal window hash
    window.onhashchange = function(){
        webxdp_open(false);
    };

	$('.webxdp-modal-open')?.click(function() {
		webxdp_open(true);
	});

    //Close modal when excape is pressed
    $(document).on("keypress", "input", function (e) {
		if (e.key == "Escape") {
            webxdp_close();
        }
    });

    //Clode modal when clicking on the close button
    $('.webxdp-modal-close')?.click(webxdp_close);

    var webxdpOpen = false;
    //Close modal function
    function webxdp_close(){
    	if (webxdpOpen) {
			$('.webxdp-overlay')?.hide();
			$('body')?.css('overflow-y', ' auto');
			history.pushState("", document.title, window.location.pathname + window.location.search);
			webxdpOpen = false;
		}
    }

    //Open modal function
    function webxdp_open(direct){
		const x = $('.webxdp-overlay')
        if (direct || location.hash == '#webxdp-form' && x.length > 0) {
			x.show();
            $('body')?.css('overflow-y', 'hidden');
			webxdpOpen = true;
        }
    }

    //copy value of ul choices to corresponding input field
    $( '.webxdp_options' )?.change(function() {
        var name = this.attributes['webxdp-name'].value;
        var value = $('input[name="'+name+'"]:checked')?.val();
        if (value) {
            $("#webxdp-"+name).val(value);
            const el = $('#'+name);
            el.val(value);
            el.trigger('change');
        }
    });

    function triggerCheckoutUpdate(delay = 400) {
        setTimeout(() => $('body').trigger('update_checkout'), delay);
    }

    $(document).on('change', '#webxdp_fee_recovery, input[name="payment_method"]', function () {
        if ($(this).is('#webxdp_fee_recovery') || $('#webxdp_fee_recovery').prop('checked')) {
            triggerCheckoutUpdate();
        }
    });

    //copy value of range slider
    $( '#webxdp-range' )?.on('input', function () {
        const range = $( '#webxdp-range' );
        const amount = $('#webxdp-donation-amount');
        amount.val(range.val());
        if (range.val() == range.attr('max')) {
            amount.select();
        }
    });
    //copy value of amount input to range slider
    $( '.webxdp-amount-range-field' )?.on('input', function () {
        $('#webxdp-range')?.val($( '#webxdp-donation-amount' )?.val());
    });

    //Select the right donation suggestion field and display description
    $('#webxdp-donation-amount').on('change', function () {
        var name = '#webxdp_amount_' + $('#webxdp-donation-amount').val().replace('.', '-');
        console.log('Donation amount changed:', $('#webxdp-donation-amount').val());
        if ($(name).length == 0) {
            $('#webxdp_value_other').prop("checked", true);
            $('#webxdp-description').text('');
            console.log('No matching amount found, setting to "Other"');
        } else {
            $(name).prop("checked", true);
            var description = 'Seva: ' + selectedOption.attr('data-description');
            $('#webxdp-description').text(description ? description : '');
            console.log('Description updated:', description);
        }
    });

    //Handle click on amount buttons to display description
    $('.webxdp_options input[type="radio"]').on('change', function () {
        var description = 'Seva: ' + selectedOption.attr('data-description');
        $('#webxdp-description').text(description ? description : '');
        console.log('Amount button clicked, description updated:', description);
    });

    // Update description when donation amount input changes
    $('#webxdp-donation-amount').on('change', function () {
        var selectedValue = $(this).val();
        console.log('Donation amount changed. Selected Value:', selectedValue);
        var selectedOption = $('.webxdp_options input[type="radio"][value="' + selectedValue + '"]');
        if (selectedOption.length) {
            var description = 'Seva: ' + selectedOption.attr('data-description');
            console.log('Matching radio button found. Updating description:', description);
            $('#webxdp-description').text(description ? description : '');
        } else {
            console.log('No matching radio button found. Clearing description.');
            $('#webxdp-description').text('');
        }
    });

    //Focus donation amount textfield when "other"-button is selected
    $( '#webxdp_value_other' )?.click(function() {
        $('#webxdp-donation-amount')?.focus();
    });

    //Disable unavailable choices
    $( '.webxdp-choose-donation' )?.on('change', function() {
        $('.webxdp_su input')?.each(function() {
            if ($('#'+this.name + ' option[value="' + this.value + '"]').length == 0) {
                this.setAttribute("disabled", "true");
            } else {
                this.removeAttribute("disabled");
            }
        });
    });
});
