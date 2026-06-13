"""Script principal del mod Resize Sofa"""

import services
from interactions import ParentClass, common_interactions
from sims4.utils import flexmethod
from interactions.context import InteractionContext
import random

from .object_sets.base_game import SOFA_SETS, OBJECT_SETS


class ResizeObjectInteraction(common_interactions.CommonInteraction):
    """Interacción para cambiar el tamaño de objetos"""

    INSTANCE_TUNING_DEFINITIONS = (
        common_interactions.CommonInteraction.INSTANCE_TUNING_DEFINITIONS
    )

    def _run_interaction_gen(self, timeline):
        """Ejecuta la interacción de resize"""
        target_object = self.target
        
        # Obtener el set de objetos
        object_set = self._get_object_set(target_object.definition.id)
        
        if not object_set:
            return False
        
        # Abrir el slider UI
        self._show_resize_slider(object_set, target_object)
        yield timeline.empty_sequence()
        return True

    @staticmethod
    def _get_object_set(object_id):
        """Busca el set de objetos por ID"""
        for set_name, sizes in OBJECT_SETS.items():
            for size_key, size_data in sizes.items():
                if size_data["id"] == object_id:
                    return sizes
        return None

    @staticmethod
    def _show_resize_slider(object_set, target_object):
        """Muestra el slider UI para seleccionar tamaño"""
        # Aquí se conectaría al recurso UI (slider_dialog.xml)
        # Por ahora es un placeholder
        print(f"[ResizeMod] Abriendo slider para {target_object.definition.name}")
        print(f"[ResizeMod] Objetos disponibles: {object_set}")

    @staticmethod
    def replace_object(current_object, new_object_id, household):
        """Reemplaza un objeto por otro del mismo set"""
        try:
            # Obtener datos del objeto actual
            current_pos = current_object.position
            current_rot = current_object.rotation
            current_price = current_object.current_value
            
            # Obtener datos del nuevo objeto
            new_object_data = None
            for set_name, sizes in OBJECT_SETS.items():
                for size_key, size_data in sizes.items():
                    if size_data["id"] == new_object_id:
                        new_object_data = size_data
                        break
            
            if not new_object_data:
                print(f"[ResizeMod] Error: No se encontró el objeto ID {new_object_id}")
                return False
            
            new_price = new_object_data["price"]
            price_difference = new_price - current_price
            
            # Destruir objeto actual
            current_object.destroy()
            
            # Crear objeto nuevo
            object_manager = services.object_manager(household.home_zone_id)
            if object_manager:
                new_object = object_manager.create_object_in_hidden_inventory(
                    new_object_id,
                    household.id
                )
                
                if new_object:
                    new_object.move_to(
                        current_pos.x,
                        current_pos.y,
                        current_pos.z
                    )
                    new_object.rotation = current_rot
            
            # Ajustar simoleones
            if price_difference != 0:
                household.add_currency_amount(
                    0,  # Currency type (simoleones)
                    -price_difference,
                    "Resize Sofa Mod"
                )
            
            print(f"[ResizeMod] Objeto reemplazado exitosamente")
            print(f"[ResizeMod] Diferencia de precio: {price_difference}")
            return True
            
        except Exception as e:
            print(f"[ResizeMod] Error al reemplazar objeto: {str(e)}")
            return False
